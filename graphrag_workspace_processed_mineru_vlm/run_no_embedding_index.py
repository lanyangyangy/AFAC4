from __future__ import annotations

import asyncio
import hashlib
import json
import math
import os
import re
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Iterable

import pandas as pd

import graphrag.api as api
from graphrag.config.load_config import load_config
from graphrag.index.operations.finalize_community_reports import (
    finalize_community_reports,
)
from graphrag.index.typing.context import PipelineRunContext
from graphrag.index.typing.workflow import WorkflowFunctionOutput
from graphrag.index.workflows.factory import PipelineFactory


ROOT = Path(__file__).resolve().parent
SOURCE_ENV = ROOT.parent / ".env"

TOKEN_RE = re.compile(r"[A-Za-z0-9]+|[\u4e00-\u9fff]+")
NUMBER_RE = re.compile(r"\d+(?:,\d{3})*(?:\.\d+)?%?")
MONEY_RE = re.compile(
    r"\d+(?:,\d{3})*(?:\.\d+)?\s*(?:亿元|万元|元|人民币|%|bp|BP)"
)
DATE_RE = re.compile(r"20\d{2}\s*年\s*\d{1,2}\s*月(?:\s*\d{1,2}\s*日)?")
DOC_RE = re.compile(r"《[^》]{2,80}》")
INSTRUMENT_RE = re.compile(
    r"[\u4e00-\u9fffA-Za-z0-9（）()·\-]{2,90}?"
    r"(?:可转换公司债券|公司债券|债券募集说明书|募集说明书|保险合同)"
)
SECTION_LINE_RE = re.compile(r"^\[章节路径:\s*(.*?)\]\s*$", re.MULTILINE)
HEADING_RE = re.compile(r"^#{1,6}\s+(.{2,90})$", re.MULTILINE)
TABLE_DEF_RE = re.compile(
    r"<td>([^<]{1,40})</td>\s*<td>指</td>\s*<td>([^<]{2,120})</td>"
)
ORG_RE = re.compile(
    r"[\u4e00-\u9fffA-Za-z0-9（）()·\-]{2,60}?"
    r"(?:股份有限公司|有限责任公司|结算有限责任公司|公司|集团|银行|交易所|委员会|协会|中心|部门|"
    r"事务所|控股|有限合伙|"
    r"监管机构|交易中心|结算有限责任公司|股份有限公司|有限责任公司)"
)

FINANCIAL_TERMS = [
    "主体信用等级",
    "债项信用评级",
    "评级展望",
    "资产负债率",
    "所有者权益",
    "净资产",
    "总资产",
    "营业收入",
    "营业利润",
    "净利润",
    "现金流",
    "经营活动现金流",
    "偿债能力",
    "有息债务",
    "募集资金",
    "票面利率",
    "担保",
    "抵押",
    "质押",
    "回售",
    "赎回",
    "违约",
    "信息披露",
    "财务报表",
    "审计报告",
    "关联交易",
    "重大事项",
    "风险提示",
    "承诺事项",
    "债券持有人会议",
    "受托管理协议",
    "保险责任",
    "等待期",
    "免赔额",
    "保险金额",
    "保险费",
    "现金价值",
    "退保",
    "理赔",
    "合同条款",
]
FINANCIAL_RE = re.compile("|".join(re.escape(term) for term in FINANCIAL_TERMS))

STOPWORDS = {
    "的",
    "了",
    "和",
    "与",
    "及",
    "或",
    "在",
    "为",
    "是",
    "中",
    "对",
    "下",
    "上",
    "本",
    "该",
    "以下",
    "关于",
    "根据",
    "哪些",
    "哪项",
    "正确",
    "错误",
    "描述",
    "选项",
}

GENERIC_ENTITIES = {
    "公司",
    "有限公司",
    "股份有限公司",
    "有限责任公司",
    "本公司",
    "发行人",
    "承销商",
    "投资者",
    "债券",
    "本期债券",
    "本次债券",
    "报告期",
    "风险",
    "合同",
    "条款",
    "重大事项",
    "上市公司",
    "母公司",
    "子公司",
    "公司及其子公司",
    "高级管理人",
    "中国证券",
}
BAD_ENTITY_SUBSTRINGS = (
    "向不特定对象发行可转换公司",
    "面向专业投资者公开发行公司",
)


def load_root_env() -> None:
    if not SOURCE_ENV.exists():
        return
    for line in SOURCE_ENV.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip())

    if "DASHSCOPE_API_KEY" in os.environ:
        os.environ["GRAPHRAG_API_KEY"] = os.environ["DASHSCOPE_API_KEY"]
    if "API_BASE_URL" in os.environ:
        os.environ["GRAPHRAG_API_BASE"] = os.environ["API_BASE_URL"]


def fail_if_embedding_enabled(config: Any) -> None:
    embedding_models = getattr(config, "embedding_models", None)
    if embedding_models:
        raise RuntimeError("Embedding models are configured, but this run forbids embeddings.")

    workflows = [str(item).lower() for item in getattr(config, "workflows", [])]
    blocked = [item for item in workflows if "embedding" in item or "embed" in item]
    if blocked:
        raise RuntimeError(f"Embedding workflow is enabled: {blocked}")


def normalize_text(value: str) -> str:
    value = re.sub(r"\s+", "", str(value))
    return value.strip("，。；：、,.!?！？（）()[]【】<>《》\"'")


def normalize_entity(value: str) -> str:
    value = normalize_text(value)
    value = re.sub(r"^[A-Za-z]\d+号", "", value)
    if re.search(r"[A-Za-z]", value):
        value = value.upper()
    return value


def is_useful_entity(value: str) -> bool:
    if not (2 <= len(value) <= 90):
        return False
    if value in STOPWORDS or value in GENERIC_ENTITIES:
        return False
    if any(item in value for item in BAD_ENTITY_SUBSTRINGS):
        return False
    if re.fullmatch(
        r"(TEXT\d+|FINANCIAL_[A-Z_]+|REGULATORY|INSURANCE|RESEARCH)", value
    ):
        return False
    if value.isdigit():
        return False
    if re.fullmatch(r"\d+(?:\.\d+)?", value):
        return False
    return True


def classify_entity(value: str) -> str:
    if DOC_RE.fullmatch(value):
        return "regulation_or_document"
    if INSTRUMENT_RE.fullmatch(value):
        return "financial_instrument"
    if MONEY_RE.fullmatch(value) or DATE_RE.fullmatch(value):
        return "financial_value"
    if FINANCIAL_RE.fullmatch(value):
        return "financial_term"
    if any(value.endswith(suffix) for suffix in ("债券", "基金", "股票", "票据")):
        return "financial_instrument"
    if ORG_RE.fullmatch(value):
        return "organization"
    if ">" in value or value.startswith("SECTION:"):
        return "section"
    return "keyword"


def iter_unique(values: Iterable[str], limit: int) -> list[str]:
    result: list[str] = []
    seen: set[str] = set()
    for raw in values:
        value = normalize_entity(raw)
        if not is_useful_entity(value) or value in seen:
            continue
        seen.add(value)
        result.append(value)
        if len(result) >= limit:
            break
    return result


def section_path_from_text(text: str, title: str) -> str:
    match = SECTION_LINE_RE.search(text)
    if match:
        return match.group(1).strip()
    parts = [part.strip() for part in re.split(r"\s*/\s*", title) if part.strip()]
    return parts[-1] if parts else ""


def section_entities(section_path: str, title: str) -> list[str]:
    candidates: list[str] = []
    if section_path:
        parts = [normalize_text(part) for part in re.split(r"\s*>\s*", section_path)]
        parts = [part for part in parts if is_useful_entity(part)]
        if parts:
            candidates.append("SECTION:" + " > ".join(parts[-2:]))
            candidates.extend(parts[-3:])

    title_parts = [normalize_text(part) for part in re.split(r"\s*/\s*", title)]
    candidates.extend(part for part in title_parts if is_useful_entity(part))
    return iter_unique(candidates, limit=6)


def extract_definition_pairs(text: str) -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = []
    for alias, full_name in TABLE_DEF_RE.findall(text):
        alias = normalize_entity(alias)
        full_name = normalize_entity(full_name)
        if is_useful_entity(alias) and is_useful_entity(full_name):
            pairs.append((alias, full_name))
        if len(pairs) >= 8:
            break
    return pairs


def extract_terms(text: str, section_path: str, title: str) -> list[tuple[str, str]]:
    candidates: list[str] = []
    candidates.extend(section_entities(section_path, title))
    candidates.extend(DOC_RE.findall(text))
    candidates.extend(INSTRUMENT_RE.findall(text))
    candidates.extend(ORG_RE.findall(text))
    candidates.extend(FINANCIAL_RE.findall(text))
    candidates.extend(DATE_RE.findall(text))
    candidates.extend(MONEY_RE.findall(text)[:5])

    for heading in HEADING_RE.findall(text):
        heading = normalize_text(heading)
        if 2 <= len(heading) <= 50:
            candidates.append(heading)

    for token in TOKEN_RE.findall(f"{section_path}\n{text}")[:300]:
        token = normalize_text(token)
        if len(token) >= 3 and token not in STOPWORDS:
            if any(term in token for term in FINANCIAL_TERMS[:18]):
                candidates.append(token[:80])

    entities: list[tuple[str, str]] = []
    for value in iter_unique(candidates, limit=24):
        entities.append((value, classify_entity(value)))
    return entities


def stable_description(entity: str, entity_type: str, sample_text: str) -> str:
    snippet = re.sub(r"\s+", " ", sample_text).strip()
    if len(snippet) > 220:
        snippet = snippet[:220] + "..."
    return f"{entity_type}: {entity}. Source context: {snippet}"


def edge_key(source: str, target: str) -> tuple[str, str]:
    return tuple(sorted((source, target)))


async def run_extract_graph_zh_rules(
    config: Any, context: PipelineRunContext
) -> WorkflowFunctionOutput:
    del config
    text_units = await context.output_table_provider.read_dataframe("text_units")
    documents = await context.output_table_provider.read_dataframe("documents")
    doc_titles = dict(zip(documents["id"], documents["title"], strict=False))

    entity_types: dict[str, str] = {}
    entity_text_units: dict[str, set[str]] = defaultdict(set)
    entity_samples: dict[str, str] = {}
    edge_text_units: dict[tuple[str, str], set[str]] = defaultdict(set)
    edge_weight: Counter[tuple[str, str]] = Counter()
    edge_reasons: dict[tuple[str, str], set[str]] = defaultdict(set)

    for row in text_units.itertuples(index=False):
        text = str(row.text)
        title = str(doc_titles.get(row.document_id, ""))
        section_path = section_path_from_text(text, title)
        entities = extract_terms(text, section_path, title)
        definition_pairs = extract_definition_pairs(text)

        for alias, full_name in definition_pairs:
            entities.append((alias, classify_entity(alias)))
            entities.append((full_name, classify_entity(full_name)))

        unique_entities = []
        seen_names: set[str] = set()
        for name, entity_type in entities:
            if name in seen_names:
                continue
            seen_names.add(name)
            unique_entities.append((name, entity_type))
            entity_types.setdefault(name, entity_type)
            entity_text_units[name].add(row.id)
            entity_samples.setdefault(name, text)

        sections = [name for name, entity_type in unique_entities if entity_type == "section"]
        orgs = [name for name, entity_type in unique_entities if entity_type == "organization"]
        docs = [
            name
            for name, entity_type in unique_entities
            if entity_type in {"regulation_or_document", "financial_instrument"}
        ]
        terms = [
            name
            for name, entity_type in unique_entities
            if entity_type in {"financial_term", "financial_value", "keyword"}
        ]

        anchors = (sections[:2] + orgs[:4] + docs[:3])[:6]
        selected = (orgs + docs + terms + sections)[:14]
        unit_edges: set[tuple[str, str]] = set()

        for source in anchors or selected[:1]:
            for target in selected:
                if source == target:
                    continue
                key = edge_key(source, target)
                unit_edges.add(key)
                edge_reasons[key].add("section/keyword proximity")
                if len(unit_edges) >= 30:
                    break
            if len(unit_edges) >= 30:
                break

        for alias, full_name in definition_pairs:
            key = edge_key(alias, full_name)
            unit_edges.add(key)
            edge_reasons[key].add("definition table")

        for key in unit_edges:
            edge_text_units[key].add(row.id)
            edge_weight[key] += 1

    entities_rows = [
        {
            "title": title,
            "type": entity_types.get(title, "unknown"),
            "description": stable_description(
                title, entity_types.get(title, "unknown"), entity_samples[title]
            ),
            "text_unit_ids": sorted(ids),
            "frequency": len(ids),
        }
        for title, ids in entity_text_units.items()
    ]
    relationships_rows = [
        {
            "source": source,
            "target": target,
            "description": (
                f"{source} and {target} are linked by "
                f"{', '.join(sorted(edge_reasons[(source, target)]))} in MinerU chunks."
            ),
            "weight": float(edge_weight[(source, target)]),
            "text_unit_ids": sorted(ids),
        }
        for (source, target), ids in edge_text_units.items()
        if source in entity_text_units and target in entity_text_units
    ]

    entities = pd.DataFrame(
        entities_rows,
        columns=["title", "type", "description", "text_unit_ids", "frequency"],
    )
    relationships = pd.DataFrame(
        relationships_rows,
        columns=["source", "target", "description", "weight", "text_unit_ids"],
    )

    if len(entities) > 10000:
        entities["_priority"] = entities["type"].map(
            {
                "organization": 5,
                "regulation_or_document": 4,
                "financial_instrument": 4,
                "section": 3,
                "financial_term": 2,
                "financial_value": 1,
            }
        ).fillna(0)
        keep = set(
            entities.sort_values(
                ["frequency", "_priority", "title"], ascending=[False, False, True]
            )
            .head(10000)["title"]
            .tolist()
        )
        entities = entities[entities["title"].isin(keep)].drop(columns=["_priority"])
        relationships = relationships[
            relationships["source"].isin(keep) & relationships["target"].isin(keep)
        ].copy()

    if len(relationships) > 50000:
        relationships = (
            relationships.sort_values(
                ["weight", "source", "target"], ascending=[False, True, True]
            )
            .head(50000)
            .copy()
        )

    entities = entities.sort_values(["frequency", "title"], ascending=[False, True])
    relationships = relationships.sort_values(
        ["weight", "source", "target"], ascending=[False, True, True]
    )

    await context.output_table_provider.write_dataframe("entities", entities)
    await context.output_table_provider.write_dataframe("relationships", relationships)

    return WorkflowFunctionOutput(
        result={
            "entity_count": len(entities),
            "relationship_count": len(relationships),
            "sample_entities": entities.head(5).to_dict("records"),
            "sample_relationships": relationships.head(5).to_dict("records"),
        }
    )


def coerce_list(value: Any) -> list[Any]:
    if value is None:
        return []
    if isinstance(value, list):
        return value
    if isinstance(value, tuple):
        return list(value)
    if hasattr(value, "tolist"):
        return value.tolist()
    return [value]


def text_snippet(value: str, limit: int = 420) -> str:
    value = re.sub(r"\s+", " ", str(value)).strip()
    if len(value) > limit:
        return value[:limit] + "..."
    return value


def make_report_content(
    title: str,
    entities: list[dict[str, Any]],
    relationships: list[dict[str, Any]],
    text_units: list[str],
) -> tuple[str, str, list[dict[str, str]], str, float]:
    top_entities = [str(item.get("title", "")) for item in entities[:8]]
    top_relations = [
        f"{item.get('source', '')} - {item.get('target', '')}"
        for item in relationships[:6]
    ]
    entity_text = "、".join(top_entities) if top_entities else "无主要实体"
    relation_text = "；".join(top_relations) if top_relations else "无高权重关系"
    snippets = "\n".join(f"- {text_snippet(text)}" for text in text_units[:3])

    summary = f"{title} 由规则图构建，核心实体包括：{entity_text}。"
    findings = [
        {
            "summary": "核心实体",
            "explanation": f"该社区的高频或高连接实体为：{entity_text}。",
        },
        {
            "summary": "主要关系",
            "explanation": f"社区内的主要关系为：{relation_text}。",
        },
    ]
    if snippets:
        findings.append(
            {
                "summary": "代表文本",
                "explanation": "该社区关联的 MinerU 文本片段可用于定位原文证据。",
            }
        )

    rank = min(10.0, 1.0 + math.log1p(len(entities) + len(relationships)) * 1.8)
    full_content = (
        f"# {title}\n\n"
        f"## Summary\n{summary}\n\n"
        f"## Key Entities\n{entity_text}\n\n"
        f"## Key Relationships\n{relation_text}\n\n"
        f"## Representative Text Units\n{snippets}"
    ).strip()
    rating_explanation = (
        "Rule score based on the number of clustered entities and relationships; "
        "no embedding model was used."
    )
    return summary, full_content, findings, rating_explanation, round(rank, 3)


async def run_create_community_reports_rules(
    config: Any, context: PipelineRunContext
) -> WorkflowFunctionOutput:
    del config
    communities = await context.output_table_provider.read_dataframe("communities")
    entities = await context.output_table_provider.read_dataframe("entities")
    relationships = await context.output_table_provider.read_dataframe("relationships")
    text_units = await context.output_table_provider.read_dataframe("text_units")

    entity_by_id = entities.set_index("id").to_dict("index") if not entities.empty else {}
    rel_by_id = (
        relationships.set_index("id").to_dict("index") if not relationships.empty else {}
    )
    text_by_id = (
        dict(zip(text_units["id"], text_units["text"], strict=False))
        if not text_units.empty
        else {}
    )

    report_rows: list[dict[str, Any]] = []
    for row in communities.to_dict("records"):
        entity_rows = [
            entity_by_id[item]
            for item in coerce_list(row.get("entity_ids"))
            if item in entity_by_id
        ]
        relationship_rows = [
            rel_by_id[item]
            for item in coerce_list(row.get("relationship_ids"))
            if item in rel_by_id
        ]
        unit_texts = [
            text_by_id[item]
            for item in coerce_list(row.get("text_unit_ids"))
            if item in text_by_id
        ]

        entity_rows.sort(
            key=lambda item: (
                int(item.get("degree") or 0),
                int(item.get("frequency") or 0),
                str(item.get("title") or ""),
            ),
            reverse=True,
        )
        relationship_rows.sort(
            key=lambda item: (
                float(item.get("weight") or 0),
                int(item.get("combined_degree") or 0),
            ),
            reverse=True,
        )

        top_names = [str(item.get("title", "")) for item in entity_rows[:3]]
        title = (
            f"Community {int(row['community'])}: " + " / ".join(top_names)
            if top_names
            else str(row.get("title") or f"Community {int(row['community'])}")
        )
        summary, full_content, findings, rating_explanation, rank = make_report_content(
            title, entity_rows, relationship_rows, unit_texts
        )
        full_content_json = json.dumps(
            {
                "title": title,
                "summary": summary,
                "findings": findings,
                "rank": rank,
                "rating_explanation": rating_explanation,
            },
            ensure_ascii=False,
        )
        report_rows.append(
            {
                "community": int(row["community"]),
                "level": int(row["level"]),
                "title": title,
                "summary": summary,
                "full_content": full_content,
                "full_content_json": full_content_json,
                "rank": rank,
                "rating_explanation": rating_explanation,
                "findings": findings,
            }
        )

    reports = pd.DataFrame(
        report_rows,
        columns=[
            "community",
            "level",
            "title",
            "summary",
            "full_content",
            "full_content_json",
            "rank",
            "rating_explanation",
            "findings",
        ],
    )
    output = finalize_community_reports(reports, communities)
    await context.output_table_provider.write_dataframe("community_reports", output)

    return WorkflowFunctionOutput(
        result={
            "community_report_count": len(output),
            "sample_reports": output.head(5).to_dict("records"),
        }
    )


def stable_id(*parts: str) -> str:
    return hashlib.sha256("\x1f".join(parts).encode("utf-8")).hexdigest()


async def main() -> int:
    load_root_env()
    config = load_config(ROOT)
    fail_if_embedding_enabled(config)
    PipelineFactory.register("extract_graph_zh_rules", run_extract_graph_zh_rules)
    PipelineFactory.register(
        "create_community_reports_rules", run_create_community_reports_rules
    )
    outputs = await api.build_index(config=config, callbacks=[], verbose=False)
    status = [
        {"workflow": item.workflow, "error": str(item.error) if item.error else None}
        for item in outputs
    ]
    (ROOT / "output" / "run_status_no_embedding.json").write_text(
        json.dumps(status, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    for item in status:
        state = "ERROR " + item["error"] if item["error"] else "ok"
        print(f"{item['workflow']}: {state}")
    return 1 if any(item["error"] for item in status) else 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
