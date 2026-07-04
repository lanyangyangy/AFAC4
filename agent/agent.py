"""
Agent 模块：金融长文本问答 Agent 核心逻辑（Baseline 版本）。

Baseline 策略：
1. A 组直接读取 doc_ids 对应的已解析文档内容
2. 单轮 LLM 调用，文档 + 问题 + 选项 → 答案
3. 简单截断策略控制上下文长度
4. 答案规范化与校验
"""

import os
import re
import json
import ast
import sys
import math
import tempfile
import subprocess
from collections import Counter
from typing import Dict, List, Optional, Tuple, Any, Set
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path

try:
    from src.utils.retrieval import tokenize
except Exception:
    _TOKEN_RE = re.compile(r"[A-Za-z0-9]+|[\u4e00-\u9fff]+")
    try:
        import jieba
    except Exception:
        jieba = None

    def tokenize(text: str) -> List[str]:
        text = text or ""
        if jieba is not None:
            return [
                token.strip().lower()
                for token in jieba.cut(text)
                if token and token.strip()
            ]

        tokens: List[str] = []
        for match in _TOKEN_RE.finditer(text):
            token = match.group(0).lower()
            if not token:
                continue
            if re.fullmatch(r"[\u4e00-\u9fff]+", token):
                if len(token) <= 12:
                    tokens.append(token)
                for size in (2, 3, 4):
                    if len(token) >= size:
                        tokens.extend(
                            token[index : index + size]
                            for index in range(0, len(token) - size + 1)
                        )
            else:
                tokens.append(token)
        return tokens


PROJECT_ROOT = Path(__file__).resolve().parents[1]

try:
    from src.utils.llm_client import LLMClient
except Exception:

    @dataclass
    class _LLMUsage:
        prompt_tokens: int = 0
        completion_tokens: int = 0

        @property
        def total_tokens(self) -> int:
            return self.prompt_tokens + self.completion_tokens

    @dataclass
    class _LLMResponse:
        content: str
        finish_reason: str = "stop"
        usage: _LLMUsage = field(default_factory=_LLMUsage)

    class LLMClient:
        """Small OpenAI-compatible client used when src.utils is unavailable."""

        def __init__(
            self,
            api_key: Optional[str],
            base_url: str,
            model: str,
            temperature: float = 0.0,
        ):
            self.api_key = api_key or os.getenv("DASHSCOPE_API_KEY")
            self.base_url = (base_url or os.getenv("API_BASE_URL") or "").rstrip("/")
            self.model = model or os.getenv("MODEL_NAME", "qwen-plus")
            self.temperature = temperature

        def chat(self, messages: List[Dict], max_tokens: int = 4096) -> _LLMResponse:
            if not self.api_key:
                raise RuntimeError("DASHSCOPE_API_KEY is not set")
            if not self.base_url:
                raise RuntimeError("API_BASE_URL is not set")

            import urllib.error
            import urllib.request

            payload = {
                "model": self.model,
                "messages": messages,
                "temperature": self.temperature,
                "max_tokens": max_tokens,
            }
            data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            request = urllib.request.Request(
                f"{self.base_url}/chat/completions",
                data=data,
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json",
                },
                method="POST",
            )
            try:
                with urllib.request.urlopen(request, timeout=120) as response:
                    body = json.loads(response.read().decode("utf-8"))
            except urllib.error.HTTPError as exc:
                detail = exc.read().decode("utf-8", errors="ignore")
                raise RuntimeError(f"LLM HTTP {exc.code}: {detail[:1000]}") from exc

            choice = (body.get("choices") or [{}])[0]
            message = choice.get("message") or {}
            usage = body.get("usage") or {}
            return _LLMResponse(
                content=str(message.get("content") or ""),
                finish_reason=str(choice.get("finish_reason") or "stop"),
                usage=_LLMUsage(
                    prompt_tokens=int(usage.get("prompt_tokens") or 0),
                    completion_tokens=int(usage.get("completion_tokens") or 0),
                ),
            )

try:
    from src.utils.helpers import load_config, normalize_answer
except Exception:

    def load_config(path: Optional[Any] = None) -> Dict:
        import yaml

        config_path = Path(path) if path else PROJECT_ROOT / "config" / "config.yaml"
        return yaml.safe_load(config_path.read_text(encoding="utf-8"))

    def normalize_answer(raw: str, answer_format: str) -> str:
        letters = re.findall(r"[A-D]", (raw or "").upper())
        if answer_format == "multi":
            return "".join(sorted(set(letters)))
        return letters[0] if letters else ""

try:
    from agent.table_normalizer import normalize_tables_in_text
except Exception:
    try:
        from table_normalizer import normalize_tables_in_text
    except Exception:

        def normalize_tables_in_text(
            text: str,
            max_kv_lines_per_table: int = 120,
        ) -> str:
            return text


@dataclass
class TokenUsage:
    """Token 消耗追踪"""
    prompt_tokens: int = 0
    completion_tokens: int = 0

    @property
    def total_tokens(self) -> int:
        return self.prompt_tokens + self.completion_tokens


@dataclass
class Evidence:
    """证据条目"""
    doc_id: str
    content: str
    source: str
    relevance_score: float = 0.0


@dataclass
class RetrievedChunk:
    """Retriever output used by the agent."""

    doc_id: str
    content: str
    source: str
    score: float


def _resolve_project_path(path_value: Any) -> Path:
    path = Path(path_value)
    if path.is_absolute():
        return path
    return PROJECT_ROOT / path


def _query_text(question: Dict) -> str:
    parts = [
        str(question.get("question", "")),
        str(question.get("type", "")),
    ]
    parts.extend(str(value) for value in (question.get("options", {}) or {}).values())
    return "\n".join(parts)


def _normalize_scores(chunks: List[RetrievedChunk]) -> List[RetrievedChunk]:
    if not chunks:
        return chunks
    max_score = max((chunk.score for chunk in chunks), default=0.0)
    if max_score <= 0:
        return chunks
    return [
        RetrievedChunk(
            doc_id=chunk.doc_id,
            content=chunk.content,
            source=chunk.source,
            score=chunk.score / max_score,
        )
        for chunk in chunks
    ]


def _coerce_list(value: Any) -> List[Any]:
    if value is None:
        return []
    if isinstance(value, list):
        return value
    if isinstance(value, tuple):
        return list(value)
    if hasattr(value, "tolist"):
        return value.tolist()
    if isinstance(value, str):
        text = value.strip()
        if not text:
            return []
        try:
            parsed = ast.literal_eval(text)
            if isinstance(parsed, list):
                return parsed
        except Exception:
            return [value]
    return [value]


class BM25Retriever:
    """Pure lexical BM25 retriever over the question's target documents."""

    def __init__(
        self,
        top_k: int = 12,
        chunk_size: int = 1200,
        chunk_overlap: int = 200,
        max_chunk_chars: int = 1400,
        k1: float = 1.5,
        b: float = 0.75,
    ):
        self.top_k = top_k
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.max_chunk_chars = max_chunk_chars
        self.k1 = k1
        self.b = b

    def retrieve(
        self,
        question: Dict,
        documents: List[Tuple[str, str, str]],
        top_k: Optional[int] = None,
    ) -> List[RetrievedChunk]:
        chunks = self._build_chunks(documents)
        if not chunks:
            return []

        tokenized_chunks = [tokenize(chunk.content) for chunk in chunks]
        query_terms = [
            term
            for term in tokenize(_query_text(question))
            if len(term) >= 2 or any(ch.isdigit() for ch in term)
        ]
        if not query_terms:
            return []

        scores = self._bm25_scores(query_terms, tokenized_chunks)
        ranked = sorted(enumerate(scores), key=lambda item: item[1], reverse=True)
        limit = top_k or self.top_k
        results = []
        for index, score in ranked[: limit * 4]:
            if score <= 0:
                continue
            chunk = chunks[index]
            results.append(
                RetrievedChunk(
                    doc_id=chunk.doc_id,
                    content=chunk.content[: self.max_chunk_chars],
                    source=chunk.source,
                    score=float(score),
                )
            )
            if len(results) >= limit:
                break
        return results

    def _build_chunks(self, documents: List[Tuple[str, str, str]]) -> List[RetrievedChunk]:
        chunks: List[RetrievedChunk] = []
        step = max(1, self.chunk_size - self.chunk_overlap)
        for doc_id, source, content in documents:
            text = content or ""
            if not text.strip():
                continue
            for start in range(0, len(text), step):
                piece = text[start : start + self.chunk_size].strip()
                if not piece:
                    continue
                chunks.append(
                    RetrievedChunk(
                        doc_id=str(doc_id),
                        content=piece,
                        source=f"{source}#bm25-{len(chunks)}",
                        score=0.0,
                    )
                )
        return chunks

    def _bm25_scores(
        self,
        query_terms: List[str],
        tokenized_chunks: List[List[str]],
    ) -> List[float]:
        doc_count = len(tokenized_chunks)
        if doc_count == 0:
            return []

        doc_freq: Counter[str] = Counter()
        term_counts: List[Counter[str]] = []
        lengths = []
        for tokens in tokenized_chunks:
            counts = Counter(tokens)
            term_counts.append(counts)
            lengths.append(len(tokens))
            doc_freq.update(set(tokens))

        avg_len = sum(lengths) / max(1, doc_count)
        query_counter = Counter(query_terms)
        scores = []
        for counts, length in zip(term_counts, lengths):
            score = 0.0
            for term, query_count in query_counter.items():
                freq = counts.get(term, 0)
                if not freq:
                    continue
                df = doc_freq.get(term, 0)
                idf = math.log(1 + (doc_count - df + 0.5) / (df + 0.5))
                numerator = freq * (self.k1 + 1)
                denominator = freq + self.k1 * (1 - self.b + self.b * length / max(avg_len, 1))
                boost = 2.0 if any(ch.isdigit() for ch in term) else 1.0
                score += idf * numerator / max(denominator, 1e-9) * boost * min(query_count, 3)
            scores.append(score)
        return scores


class GraphRAGParquetRetriever:
    """Read the no-embedding GraphRAG parquet outputs and rank graph-linked text units."""

    def __init__(
        self,
        output_dir: Any,
        top_k: int = 12,
        max_chunk_chars: int = 1400,
        include_community_reports: bool = True,
        community_top_k: int = 3,
        text_weight: float = 1.0,
        entity_weight: float = 0.35,
        relationship_weight: float = 0.25,
        community_weight: float = 0.2,
    ):
        self.output_dir = _resolve_project_path(output_dir)
        self.top_k = top_k
        self.max_chunk_chars = max_chunk_chars
        self.include_community_reports = include_community_reports
        self.community_top_k = community_top_k
        self.text_weight = text_weight
        self.entity_weight = entity_weight
        self.relationship_weight = relationship_weight
        self.community_weight = community_weight
        self._loaded = False
        self._available = False
        self._documents: List[Dict[str, Any]] = []
        self._text_units: List[Dict[str, Any]] = []
        self._entities: List[Dict[str, Any]] = []
        self._relationships: List[Dict[str, Any]] = []
        self._communities: List[Dict[str, Any]] = []
        self._community_reports: List[Dict[str, Any]] = []
        self._doc_meta: Dict[str, Dict[str, str]] = {}

    def retrieve(
        self,
        question: Dict,
        documents: List[Tuple[str, str, str]],
        top_k: Optional[int] = None,
    ) -> List[RetrievedChunk]:
        self._load()
        if not self._available:
            return []

        domain = str(question.get("domain", ""))
        target_doc_ids = {str(doc_id) for doc_id in question.get("doc_ids", [])}
        allowed_document_ids = self._allowed_document_ids(domain, target_doc_ids, documents)
        if not allowed_document_ids:
            return []

        query_terms = [
            term
            for term in tokenize(_query_text(question))
            if len(term) >= 2 or any(ch.isdigit() for ch in term)
        ]
        if not query_terms:
            return []

        entity_scores = self._score_entities(query_terms)
        relationship_scores = self._score_relationships(query_terms)
        allowed_units = [
            row
            for row in self._text_units
            if str(row.get("document_id")) in allowed_document_ids
        ]

        results = self._rank_text_units(
            allowed_units,
            query_terms,
            entity_scores,
            relationship_scores,
        )
        if self.include_community_reports:
            results.extend(
                self._rank_community_reports(
                    allowed_units,
                    query_terms,
                    target_doc_ids,
                )
            )

        results = sorted(results, key=lambda item: item.score, reverse=True)
        return results[: top_k or self.top_k]

    def _load(self) -> None:
        if self._loaded:
            return
        self._loaded = True
        required = [
            "documents.parquet",
            "text_units.parquet",
            "entities.parquet",
            "relationships.parquet",
        ]
        if not self.output_dir.exists() or any(
            not (self.output_dir / name).exists() for name in required
        ):
            return

        if not self._load_parquet_records():
            if not self._load_json_cache():
                self._build_json_cache_with_uv()
                self._load_json_cache()

        if not self._documents or not self._text_units:
            return

        self._doc_meta = {}
        for row in self._documents:
            raw = row.get("raw_data") or {}
            if isinstance(raw, str):
                try:
                    raw = ast.literal_eval(raw)
                except Exception:
                    raw = {}
            title = str(row.get("title", ""))
            domain = str(raw.get("domain") or self._title_part(title, 0))
            doc_id = str(raw.get("doc_id") or self._title_part(title, 1))
            self._doc_meta[str(row["id"])] = {
                "domain": domain,
                "doc_id": doc_id,
                "source_path": str(raw.get("source_path") or f"{domain}/{doc_id}"),
                "title": title,
            }
        self._available = True

    def _load_parquet_records(self) -> bool:
        try:
            import pandas as pd

            self._documents = pd.read_parquet(
                self.output_dir / "documents.parquet"
            ).to_dict("records")
            self._text_units = pd.read_parquet(
                self.output_dir / "text_units.parquet"
            ).to_dict("records")
            self._entities = pd.read_parquet(
                self.output_dir / "entities.parquet"
            ).to_dict("records")
            self._relationships = pd.read_parquet(
                self.output_dir / "relationships.parquet"
            ).to_dict("records")
            if (self.output_dir / "communities.parquet").exists():
                self._communities = pd.read_parquet(
                    self.output_dir / "communities.parquet"
                ).to_dict("records")
            if (self.output_dir / "community_reports.parquet").exists():
                self._community_reports = pd.read_parquet(
                    self.output_dir / "community_reports.parquet"
                ).to_dict("records")
            return True
        except Exception:
            return False

    def _load_json_cache(self) -> bool:
        cache_path = self.output_dir / "retrieval_cache.json"
        if not cache_path.exists():
            return False
        try:
            payload = json.loads(cache_path.read_text(encoding="utf-8"))
        except Exception:
            return False
        self._documents = payload.get("documents", [])
        self._text_units = payload.get("text_units", [])
        self._entities = payload.get("entities", [])
        self._relationships = payload.get("relationships", [])
        self._communities = payload.get("communities", [])
        self._community_reports = payload.get("community_reports", [])
        return bool(self._documents and self._text_units)

    def _build_json_cache_with_uv(self) -> None:
        graphrag_dir = PROJECT_ROOT / "graphrag"
        if not graphrag_dir.exists():
            return
        code = r"""
import json
from pathlib import Path
import pandas as pd

def default(value):
    if hasattr(value, "tolist"):
        return value.tolist()
    if hasattr(value, "isoformat"):
        return value.isoformat()
    return str(value)

out = Path(r"{output_dir}")
payload = {{}}
for name in [
    "documents",
    "text_units",
    "entities",
    "relationships",
    "communities",
    "community_reports",
]:
    path = out / f"{{name}}.parquet"
    if path.exists():
        payload[name] = pd.read_parquet(path).to_dict("records")
    else:
        payload[name] = []
(out / "retrieval_cache.json").write_text(
    json.dumps(payload, ensure_ascii=False, default=default),
    encoding="utf-8",
)
""".format(output_dir=str(self.output_dir))
        try:
            subprocess.run(
                ["uv", "run", "--package", "graphrag", "python", "-c", code],
                cwd=str(graphrag_dir),
                capture_output=True,
                text=True,
                timeout=120,
            )
        except Exception:
            return

    def _title_part(self, title: str, index: int) -> str:
        parts = [part.strip() for part in title.split("/") if part.strip()]
        return parts[index] if index < len(parts) else ""

    def _allowed_document_ids(
        self,
        domain: str,
        target_doc_ids: Set[str],
        documents: List[Tuple[str, str, str]],
    ) -> Set[str]:
        normalized_targets = {item.lower().lstrip("0") for item in target_doc_ids}
        allowed = {
            document_id
            for document_id, meta in self._doc_meta.items()
            if meta["domain"] == domain
            and (
                meta["doc_id"] in target_doc_ids
                or meta["doc_id"].lower().lstrip("0") in normalized_targets
            )
        }
        if allowed:
            return allowed

        fallback_doc_ids = {str(doc_id) for doc_id, _, _ in documents}
        normalized_fallback = {item.lower().lstrip("0") for item in fallback_doc_ids}
        return {
            document_id
            for document_id, meta in self._doc_meta.items()
            if meta["domain"] == domain
            and (
                meta["doc_id"] in fallback_doc_ids
                or meta["doc_id"].lower().lstrip("0") in normalized_fallback
            )
        }

    def _score_entities(self, query_terms: List[str]) -> Dict[str, float]:
        scores: Dict[str, float] = {}
        for row in self._entities:
            text = f"{row.get('title', '')}\n{row.get('type', '')}\n{row.get('description', '')}".lower()
            score = self._term_overlap_score(query_terms, text)
            if score > 0:
                scores[str(row["id"])] = score
        return scores

    def _score_relationships(self, query_terms: List[str]) -> Dict[str, float]:
        scores: Dict[str, float] = {}
        for row in self._relationships:
            text = (
                f"{row.get('source', '')}\n{row.get('target', '')}\n"
                f"{row.get('description', '')}"
            ).lower()
            score = self._term_overlap_score(query_terms, text)
            if score > 0:
                weight = float(row.get("weight") or 1.0)
                scores[str(row["id"])] = score * (1.0 + math.log1p(weight) / 10.0)
        return scores

    def _rank_text_units(
        self,
        allowed_units: List[Dict[str, Any]],
        query_terms: List[str],
        entity_scores: Dict[str, float],
        relationship_scores: Dict[str, float],
    ) -> List[RetrievedChunk]:
        results: List[RetrievedChunk] = []
        for row in allowed_units:
            text = str(row.get("text", ""))
            lexical = self._term_overlap_score(query_terms, text.lower())
            graph_score = 0.0
            for entity_id in _coerce_list(row.get("entity_ids")):
                graph_score += entity_scores.get(str(entity_id), 0.0)
            for relationship_id in _coerce_list(row.get("relationship_ids")):
                graph_score += relationship_scores.get(str(relationship_id), 0.0)
            score = (
                self.text_weight * lexical
                + self.entity_weight * graph_score
                + self.relationship_weight * len(_coerce_list(row.get("relationship_ids")))
            )
            if score <= 0:
                continue

            meta = self._doc_meta.get(str(row.get("document_id")), {})
            doc_id = meta.get("doc_id", str(row.get("document_id", "")))
            source_path = meta.get("source_path", meta.get("title", "graphrag"))
            results.append(
                RetrievedChunk(
                    doc_id=doc_id,
                    content=text[: self.max_chunk_chars],
                    source=f"{source_path}#graphrag-tu-{row.get('human_readable_id')}",
                    score=float(score),
                )
            )
        return results

    def _rank_community_reports(
        self,
        allowed_units: List[Dict[str, Any]],
        query_terms: List[str],
        target_doc_ids: Set[str],
    ) -> List[RetrievedChunk]:
        if not self._communities or not self._community_reports:
            return []
        allowed_text_unit_ids = {str(row.get("id")) for row in allowed_units}
        if not allowed_text_unit_ids:
            return []

        community_scores = []
        for row in self._communities:
            text_unit_ids = {str(item) for item in _coerce_list(row.get("text_unit_ids"))}
            overlap = len(text_unit_ids & allowed_text_unit_ids)
            if overlap:
                community_scores.append((int(row["community"]), overlap))
        if not community_scores:
            return []

        allowed_communities = {
            community
            for community, _ in sorted(
                community_scores,
                key=lambda item: item[1],
                reverse=True,
            )[: self.community_top_k * 4]
        }
        results = []
        reports = [
            row
            for row in self._community_reports
            if int(row.get("community", -1)) in allowed_communities
        ]
        for row in reports:
            content = str(row.get("full_content") or row.get("summary") or "")
            lexical = self._term_overlap_score(
                query_terms,
                f"{row.get('title', '')}\n{content}".lower(),
            )
            rank = float(row.get("rank") or 0.0)
            score = self.community_weight * (lexical + rank / 10.0)
            if score <= 0:
                continue
            doc_id = ",".join(sorted(target_doc_ids)) if target_doc_ids else "graphrag"
            results.append(
                RetrievedChunk(
                    doc_id=doc_id,
                    content=content[: self.max_chunk_chars],
                    source=f"graphrag-community-{row.get('community')}",
                    score=score,
                )
            )
        return sorted(results, key=lambda item: item.score, reverse=True)[: self.community_top_k]

    def _term_overlap_score(self, query_terms: List[str], text: str) -> float:
        if not query_terms or not text:
            return 0.0
        text = text.lower()
        score = 0.0
        seen = set()
        for term in query_terms:
            term = term.lower()
            if term in seen:
                continue
            seen.add(term)
            if term in text:
                score += 2.0 if any(ch.isdigit() for ch in term) else 1.0
        return score


class HybridGraphBM25Retriever:
    """Weighted fusion of no-embedding GraphRAG parquet retrieval and BM25."""

    def __init__(self, config: Dict):
        self.config = config
        self.top_k = int(config.get("top_k", 16))
        self.max_chunk_chars = int(config.get("max_chunk_chars", 1400))

        bm25_cfg = config.get("bm25", {}) or {}
        self.bm25_enabled = bool(bm25_cfg.get("enabled", True))
        self.bm25_weight = float(bm25_cfg.get("weight", config.get("bm25_weight", 0.55)))
        self.bm25 = BM25Retriever(
            top_k=int(bm25_cfg.get("top_k", self.top_k)),
            chunk_size=int(bm25_cfg.get("chunk_size", config.get("chunk_size", 1200))),
            chunk_overlap=int(bm25_cfg.get("chunk_overlap", config.get("chunk_overlap", 200))),
            max_chunk_chars=self.max_chunk_chars,
            k1=float(bm25_cfg.get("k1", 1.5)),
            b=float(bm25_cfg.get("b", 0.75)),
        )

        graph_cfg = config.get("graphrag", {}) or {}
        self.graphrag_enabled = bool(graph_cfg.get("enabled", True))
        self.graphrag_weight = float(
            graph_cfg.get("weight", config.get("graphrag_weight", 0.45))
        )
        graph_output = graph_cfg.get(
            "output_dir",
            graph_cfg.get(
                "workspace_dir",
                "graphrag_workspace_processed_mineru_vlm/output",
            ),
        )
        graph_output = Path(graph_output)
        if graph_output.name != "output" and not (graph_output / "documents.parquet").exists():
            graph_output = graph_output / "output"
        self.graphrag = GraphRAGParquetRetriever(
            output_dir=graph_output,
            top_k=int(graph_cfg.get("top_k", self.top_k)),
            max_chunk_chars=self.max_chunk_chars,
            include_community_reports=bool(graph_cfg.get("include_community_reports", True)),
            community_top_k=int(graph_cfg.get("community_top_k", 3)),
            text_weight=float(graph_cfg.get("text_weight", 1.0)),
            entity_weight=float(graph_cfg.get("entity_weight", 0.35)),
            relationship_weight=float(graph_cfg.get("relationship_weight", 0.25)),
            community_weight=float(graph_cfg.get("community_weight", 0.2)),
        )

    def retrieve(
        self,
        question: Dict,
        documents: List[Tuple[str, str, str]],
    ) -> List[RetrievedChunk]:
        fused: Dict[Tuple[str, str], RetrievedChunk] = {}

        if self.bm25_enabled:
            for chunk in _normalize_scores(self.bm25.retrieve(question, documents)):
                self._add_chunk(fused, chunk, self.bm25_weight, "bm25")

        if self.graphrag_enabled:
            for chunk in _normalize_scores(self.graphrag.retrieve(question, documents)):
                self._add_chunk(fused, chunk, self.graphrag_weight, "graphrag")

        results = sorted(fused.values(), key=lambda item: item.score, reverse=True)
        return results[: self.top_k]

    def _add_chunk(
        self,
        fused: Dict[Tuple[str, str], RetrievedChunk],
        chunk: RetrievedChunk,
        weight: float,
        label: str,
    ) -> None:
        content = (chunk.content or "").strip()
        if not content:
            return
        key = (chunk.doc_id, content[:240])
        weighted_score = chunk.score * weight
        existing = fused.get(key)
        source = f"{label}:{chunk.source}"
        if existing is None:
            fused[key] = RetrievedChunk(
                doc_id=chunk.doc_id,
                content=content[: self.max_chunk_chars],
                source=source,
                score=weighted_score,
            )
            return

        existing.score += weighted_score
        if source not in existing.source:
            existing.source = f"{existing.source}|{source}"


@dataclass
class MemoryState:
    """Agent 记忆状态"""
    retrieved_evidence: List[Evidence] = field(default_factory=list)
    key_facts: Dict[str, str] = field(default_factory=dict)
    reasoning_chain: List[str] = field(default_factory=list)
    token_usage: TokenUsage = field(default_factory=TokenUsage)


class ContextManager:
    """上下文管理器：简单截断（Baseline）"""

    def __init__(self, max_chars: int = 320000, max_doc_chars: int = 4000):
        # 总 prompt 截断上限
        self.max_chars = max_chars
        # 单篇文档截断上限（避免 content_filter）
        self.max_doc_chars = max_doc_chars

    def truncate_doc(self, text: str) -> str:
        """单篇文档截断"""
        if len(text) <= self.max_doc_chars:
            return text
        return text[: self.max_doc_chars] + "\n\n[文档后续内容已省略]"

    def truncate(self, text: str) -> str:
        if len(text) <= self.max_chars:
            return text
        return text[: self.max_chars] + "\n\n[文档内容已截断]"


class MemoryCompressor:
    """Rule-based Snip + Memento + structured summary before prompting."""

    def __init__(
        self,
        enabled: bool = False,
        snip_window: int = 320,
        max_snips_per_evidence: int = 3,
        max_snip_chars: int = 1200,
        max_summary_items: int = 8,
    ):
        self.enabled = enabled
        self.snip_window = snip_window
        self.max_snips_per_evidence = max_snips_per_evidence
        self.max_snip_chars = max_snip_chars
        self.max_summary_items = max_summary_items

    def compress(self, question: Dict, evidence: List[Evidence]) -> List[Evidence]:
        if not self.enabled or not evidence:
            return evidence

        terms = self._query_terms(question)
        compressed = [self._snip_evidence(item, terms) for item in evidence]
        summary = self._build_memento(question, compressed, terms)
        if summary:
            return [
                Evidence(
                    doc_id="memory",
                    content=summary,
                    source="dynamic-memory#memento",
                    relevance_score=max(
                        (item.relevance_score for item in compressed),
                        default=0.0,
                    ),
                ),
                *compressed,
            ]
        return compressed

    def _query_terms(self, question: Dict) -> List[str]:
        text_parts = [
            str(question.get("question", "")),
            str(question.get("type", "")),
        ]
        options = question.get("options", {}) or {}
        text_parts.extend(str(value) for value in options.values())
        terms = {
            term
            for term in tokenize("\n".join(text_parts))
            if len(term) >= 2 or any(ch.isdigit() for ch in term)
        }
        return sorted(terms, key=len, reverse=True)[:80]

    def _snip_evidence(self, evidence: Evidence, terms: List[str]) -> Evidence:
        if not terms or len(evidence.content) <= self.max_snip_chars:
            return evidence

        spans = self._match_spans(evidence.content, terms)
        if not spans:
            return evidence

        snippets = []
        used: List[Tuple[int, int]] = []
        for start, end in spans:
            left = max(0, start - self.snip_window)
            right = min(len(evidence.content), end + self.snip_window)
            left, right = self._expand_to_boundaries(evidence.content, left, right)
            if any(left <= old_right and right >= old_left for old_left, old_right in used):
                continue
            used.append((left, right))
            snippets.append(evidence.content[left:right].strip())
            if len(snippets) >= self.max_snips_per_evidence:
                break

        if not snippets:
            return evidence

        content = "\n...\n".join(snippets)
        if len(content) > self.max_snip_chars:
            content = content[: self.max_snip_chars].rstrip()

        return Evidence(
            doc_id=evidence.doc_id,
            content=content,
            source=f"{evidence.source}#snip",
            relevance_score=evidence.relevance_score,
        )

    def _match_spans(self, text: str, terms: List[str]) -> List[Tuple[int, int]]:
        lowered = text.lower()
        spans = []
        seen = set()
        for term in terms:
            if not term:
                continue
            needle = term.lower()
            start = lowered.find(needle)
            while start != -1:
                key = (start, start + len(term))
                if key not in seen:
                    seen.add(key)
                    spans.append(key)
                start = lowered.find(needle, start + 1)
                if len(spans) >= self.max_snips_per_evidence * 10:
                    break
        return sorted(spans, key=lambda item: item[0])

    def _expand_to_boundaries(
        self,
        text: str,
        left: int,
        right: int,
    ) -> Tuple[int, int]:
        boundary_chars = "\n。！？；;.!?"
        previous = max(text.rfind(ch, 0, left) for ch in boundary_chars)
        if previous >= 0 and left - previous <= 80:
            left = previous + 1

        next_positions = [
            text.find(ch, right)
            for ch in boundary_chars
            if text.find(ch, right) != -1
        ]
        if next_positions:
            following = min(next_positions)
            if following - right <= 80:
                right = following + 1

        return left, right

    def _build_memento(
        self,
        question: Dict,
        evidence: List[Evidence],
        terms: List[str],
    ) -> str:
        rows = []
        options = question.get("options", {}) or {}
        option_hits = {key: [] for key in options}
        seen_facts = set()

        for item in evidence:
            facts = self._extract_fact_lines(item.content, terms)
            if facts:
                joined = "；".join(facts[:2])
                fact_key = (item.doc_id, joined)
                if fact_key not in seen_facts:
                    seen_facts.add(fact_key)
                    rows.append(f"- doc={item.doc_id} source={item.source}: {joined}")

            for key, value in options.items():
                hit_count = self._option_hit_count(item.content, str(value))
                if hit_count:
                    option_hits[key].append(f"doc={item.doc_id} hits={hit_count}")

            if len(rows) >= self.max_summary_items:
                break

        option_rows = [
            f"- option {key}: " + ", ".join(values[:3])
            for key, values in option_hits.items()
            if values
        ]

        if not rows and not option_rows:
            return ""

        parts = ["Memento:"]
        if rows:
            parts.append("Key evidence:")
            parts.extend(rows[: self.max_summary_items])
        if option_rows:
            parts.append("Option coverage:")
            parts.extend(option_rows)
        return "\n".join(parts)

    def _extract_fact_lines(self, text: str, terms: List[str]) -> List[str]:
        lines = [
            line.strip()
            for line in re.split(r"[\n。；;]+", text)
            if line.strip()
        ]
        scored = []
        for line in lines:
            lowered = line.lower()
            term_hits = sum(1 for term in terms[:40] if term.lower() in lowered)
            number_hits = len(re.findall(r"\d+(?:\.\d+)?%?", line))
            if term_hits or number_hits:
                scored.append((term_hits * 2 + number_hits, line))
        scored.sort(key=lambda item: item[0], reverse=True)

        facts = []
        for _, line in scored:
            if len(line) > 180:
                line = self._focus_line(line, terms, 180)
            if line not in facts:
                facts.append(line)
            if len(facts) >= 3:
                break
        return facts

    def _focus_line(
        self,
        line: str,
        terms: List[str],
        max_chars: int,
    ) -> str:
        lowered = line.lower()
        hit_positions = [
            lowered.find(term.lower())
            for term in terms[:40]
            if term and lowered.find(term.lower()) != -1
        ]
        if not hit_positions:
            return line[:max_chars].rstrip()

        center = min(hit_positions)
        left = max(0, center - max_chars // 3)
        right = min(len(line), left + max_chars)
        left, right = self._expand_to_boundaries(line, left, right)
        focused = line[left:right].strip()
        if len(focused) > max_chars:
            focused = focused[:max_chars].rstrip()
        if left > 0:
            focused = "..." + focused
        if right < len(line):
            focused = focused + "..."
        return focused

    def _option_hit_count(self, text: str, option_text: str) -> int:
        option_terms = {
            term
            for term in tokenize(option_text)
            if len(term) >= 2 or any(ch.isdigit() for ch in term)
        }
        lowered = text.lower()
        return sum(1 for term in option_terms if term.lower() in lowered)


class PythonCalculationTool:
    """LLM-assisted local Python executor for numeric questions."""

    TRIGGER_KEYWORDS = (
        "计算",
        "增长",
        "下降",
        "同比",
        "环比",
        "比例",
        "比率",
        "占比",
        "排序",
        "最高",
        "最低",
        "最大",
        "最小",
        "合计",
        "差额",
        "倍",
        "ratio",
        "increase",
        "decrease",
        "growth",
        "financial",
        "compare",
    )

    BLOCKED_AST_NODES = (
        ast.Import,
        ast.ImportFrom,
        ast.With,
        ast.AsyncWith,
        ast.Try,
        ast.FunctionDef,
        ast.AsyncFunctionDef,
        ast.ClassDef,
        ast.Lambda,
        ast.Global,
        ast.Nonlocal,
    )
    BLOCKED_NAMES = {
        "__import__",
        "open",
        "exec",
        "eval",
        "compile",
        "input",
        "help",
        "dir",
        "vars",
        "locals",
        "globals",
        "getattr",
        "setattr",
        "delattr",
    }

    def __init__(
        self,
        enabled: bool = False,
        timeout_seconds: float = 3.0,
        max_code_chars: int = 4000,
        max_context_chars: int = 12000,
    ):
        self.enabled = enabled
        self.timeout_seconds = timeout_seconds
        self.max_code_chars = max_code_chars
        self.max_context_chars = max_context_chars

    def should_run(self, question: Dict) -> bool:
        if not self.enabled:
            return False
        text = " ".join(
            [
                str(question.get("question", "")),
                str(question.get("type", "")),
                " ".join(str(v) for v in (question.get("options", {}) or {}).values()),
            ]
        ).lower()
        return any(keyword.lower() in text for keyword in self.TRIGGER_KEYWORDS)

    def run(
        self,
        llm: LLMClient,
        question: Dict,
        evidence: List[Evidence],
    ) -> Tuple[Optional[Evidence], Dict[str, int]]:
        if not self.should_run(question):
            return None, {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}

        prompt = self._build_code_prompt(question, evidence)
        response = llm.chat([{"role": "user", "content": prompt}], max_tokens=1200)
        usage = {
            "prompt_tokens": response.usage.prompt_tokens,
            "completion_tokens": response.usage.completion_tokens,
            "total_tokens": response.usage.total_tokens,
        }

        code = self._extract_code(response.content)
        if not code:
            return self._result_evidence(
                "Python calculation skipped: model did not return executable code.",
                response.content,
            ), usage

        validation_error = self._validate_code(code)
        if validation_error:
            return self._result_evidence(
                f"Python calculation skipped: {validation_error}",
                code,
            ), usage

        output = self._execute_code(code)
        return self._result_evidence(output, code), usage

    def _build_code_prompt(self, question: Dict, evidence: List[Evidence]) -> str:
        options_text = "\n".join(
            f"{key}. {value}" for key, value in (question.get("options", {}) or {}).items()
        )
        evidence_text = "\n\n".join(
            f"[doc={item.doc_id} source={item.source} score={item.relevance_score:.2f}]\n"
            f"{item.content}"
            for item in evidence[:8]
        )
        if len(evidence_text) > self.max_context_chars:
            evidence_text = evidence_text[: self.max_context_chars].rstrip()

        return (
        "你是一位谨慎的金融问答计算助手。"
        "请只使用给定证据。编写一段简短的 Python 脚本，用于计算或比较题目所需的数值。"
        "请打印简洁的中间结果，并在最后一行以 FINAL: 开头输出最终结果。"
        "不要读取文件，不要导入模块，不要使用网络，也不要调用外部命令。"
        "如果给定证据不足以完成数值计算，请打印 FINAL: insufficient evidence。\n\n"
        f"问题：\n{question.get('question', '')}\n\n"
        f"题目类型：\n{question.get('type', '')}\n\n"
        f"选项：\n{options_text}\n\n"
        f"证据：\n{evidence_text}\n\n"
        "请只返回一个 Python 代码块。"
)


    def _extract_code(self, content: str) -> str:
        text = (content or "").strip()
        match = re.search(r"```(?:python)?\s*(.*?)```", text, flags=re.S | re.I)
        if match:
            text = match.group(1).strip()
        if len(text) > self.max_code_chars:
            text = text[: self.max_code_chars]
        return text

    def _validate_code(self, code: str) -> Optional[str]:
        try:
            tree = ast.parse(code)
        except SyntaxError as exc:
            return f"syntax error: {exc}"

        for node in ast.walk(tree):
            if isinstance(node, self.BLOCKED_AST_NODES):
                return f"blocked syntax: {type(node).__name__}"
            if isinstance(node, ast.Name) and node.id in self.BLOCKED_NAMES:
                return f"blocked name: {node.id}"
            if isinstance(node, ast.Attribute) and node.attr.startswith("__"):
                return f"blocked attribute: {node.attr}"
            if isinstance(node, ast.Call):
                func = node.func
                if isinstance(func, ast.Name) and func.id in self.BLOCKED_NAMES:
                    return f"blocked call: {func.id}"
                if isinstance(func, ast.Attribute):
                    return f"blocked method call: {func.attr}"
        return None

    def _execute_code(self, code: str) -> str:
        prelude = (
            "allowed = {'abs': abs, 'min': min, 'max': max, 'sum': sum, 'round': round, 'len': len, "
            "'range': range, 'print': print, 'float': float, 'int': int, 'str': str, 'enumerate': enumerate, "
            "'zip': zip, 'sorted': sorted}\n"
            "__builtins__ = allowed\n"
        )
        script = prelude + "\n" + code
        with tempfile.NamedTemporaryFile("w", suffix=".py", encoding="utf-8", delete=False) as handle:
            handle.write(script)
            script_path = handle.name

        try:
            completed = subprocess.run(
                [sys.executable, script_path],
                capture_output=True,
                text=True,
                timeout=self.timeout_seconds,
                cwd=tempfile.gettempdir(),
            )
            stdout = (completed.stdout or "").strip()
            stderr = (completed.stderr or "").strip()
            if completed.returncode != 0:
                return f"Python calculation failed with exit code {completed.returncode}.\nSTDERR:\n{stderr[:1200]}"
            return stdout[:2000] if stdout else "Python calculation finished with no output."
        except subprocess.TimeoutExpired:
            return f"Python calculation timed out after {self.timeout_seconds} seconds."
        finally:
            try:
                os.unlink(script_path)
            except OSError:
                pass

    def _result_evidence(self, output: str, code: str) -> Evidence:
        return Evidence(
            doc_id="calculator",
            source="python-calculator#execution",
            relevance_score=9999.0,
            content=f"Python code:\n{code.strip()}\n\nPython output:\n{output.strip()}",
        )


class PromptBuilder:
    """领域和题型感知的提示词构建器"""

    DOMAIN_INSTRUCTIONS = {
        "insurance": (
       
      
            
        ),
        "regulatory": (
           
            "法规题不要凭常识扩展，必须以条文措辞为准。"
        ),
        "financial_contracts": (
        
            # "跨文档比较时逐份确认，不要把一份文件的信息套到另一份。"
        ),
        "financial_reports": (
      
            "涉及增长、下降、比例比较时要确认年份和口径一致，若查询不到明确年份，当做对的。"
        ),
        "research": (
        
        ),
    }

    FORMAT_INSTRUCTIONS = {
        "mcq": (
            "题型策略：单选题。四个选项只有一个最符合文档；逐项排除后选择证据最直接的一项。"
            "不要因为 A 位于第一项就优先选择 A。"
        ),
        "multi": (
            "题型策略：多选题。每个选项都必须独立判断，最后必须多选"
            "没有证据、部分正确、偷换主体/年份/单位/范围的选项不要选。"
            "最终答案按字母升序输出，如 AC；不要输出分隔符。"
        ),
        "tf": (
            "题型策略：判断题。A 表示正确，B 表示错误。命题中任一关键条件与文档不符、"
            "缺少证据、主体/时间/金额/条件被扩大或缩小时，选择 B。"
        ),
    }

    TYPE_HINTS = [
        (
            ("计算", "财务", "现金流", "比例", "趋势", "增长", "下降", "ratio", "financial"),
            "专项检查：涉及数字计算或趋势比较时，先核对单位、报告期和分母口径，再判断选项。",
        ),
        (
            ("时间", "期限", "time", "date"),
            "专项检查：涉及日期、期限、生效时间时，逐一核对先后顺序和起止条件。",
        ),
        (
            ("条款", "clause", "责任", "义务", "违约", "合规", "regulation"),
            "专项检查：涉及条款或义务时，优先查找原文中的否定、例外、前置条件和适用范围。",
        ),
        (
            ("比较", "对比", "comparison", "cross"),
            "专项检查：跨文档比较时，把每个文档的对应字段分别确认后再合并判断。",
        ),
    ]

    def _domain_instruction(self, domain: str) -> str:
        return self.DOMAIN_INSTRUCTIONS.get(domain, "领域重点：金融长文本问答。以文档证据为准，逐项核对。")

    def _format_instruction(self, answer_format: str) -> str:
        return self.FORMAT_INSTRUCTIONS.get(answer_format, self.FORMAT_INSTRUCTIONS["mcq"])

    def _type_instruction(self, question_type: str) -> str:
        text = (question_type or "").lower()
        hints = [
            hint
            for keywords, hint in self.TYPE_HINTS
            if any(keyword.lower() in text for keyword in keywords)
        ]
        return "\n".join(hints)

    def build_prompt(
        self,
        question: Dict,
        evidence: List[Evidence],
        context_manager: Optional[ContextManager] = None,
    ) -> str:
        """构建单题问答提示词"""
        answer_format = question.get("answer_format", "mcq")
        domain = question.get("domain", "")
        question_type = question.get("type", "")

        # 拼接证据片段，对每段单独截断
        context_parts = []
        for index, ev in enumerate(evidence, start=1):
            content = ev.content
            if context_manager:
                content = context_manager.truncate_doc(content)
            context_parts.append(
                f"[Evidence {index} | doc={ev.doc_id} | source={ev.source} | score={ev.relevance_score:.2f}]\n"
                f"{content}"
            )
        context = "\n\n".join(context_parts)

        # 选项格式化
        options_text = "\n".join(
            [f"{k}. {v}" for k, v in question.get("options", {}).items()]
        )

        type_instruction = self._type_instruction(question_type)
        if type_instruction:
            type_instruction = f"\n{type_instruction}"

        prompt = (
            "你是一位谨慎的金融文档分析专家。请只根据给定文档回答选择题。\n"
            f"{self._domain_instruction(domain)}\n"
            f"{self._format_instruction(answer_format)}"
            f"{type_instruction}\n"
            "通用要求：\n"
            "1. 逐项核对 A/B/C/D，不要默认第一个选项正确，也不要按常见答案分布猜测。\n"
            "2. 文档未支持的选项视为不成立；文档间信息冲突时以题目指定文档的原文为准。\n"
            "3. 先在心中对 A/B/C/D 逐项判断是否有证据支持，再给出最终答案。多选题必须选择多个答案\n"
            "4. 一定要充分利用给定的证据片段，对于数字大小、先后顺序都要特别敏感，不要比较对了，但是最后给出来的结论错了。\n"
            "5. 最终必须只输出一个 JSON 对象，不要输出 Markdown，不要输出代码块。JSON 格式如下：\n"
            "{\n"
            '  "answer": "答案字母，例如 A 或 AC",\n'
            '  "analysis": "简短说明整体判断依据，必须基于证据",\n'
            '  "option_judgement": {"A": "支持/不支持及依据", "B": "...", "C": "...", "D": "..."},\n'
            '  "confidence": 0.0\n'
            "}\n\n"
            f"证据片段：\n{context}\n\n"
            f"问题：{question['question']}\n\n"
            f"题型：{answer_format}；细分类型：{question_type}\n\n"
            f"选项：\n{options_text}\n\n"
            f"JSON："
        )
        return prompt


class AnswerValidator:
    """答案校验器"""

    @staticmethod
    def validate_mcq(answer: str) -> bool:
        return answer in {"A", "B", "C", "D"}

    @staticmethod
    def validate_multi(answer: str) -> bool:
        return all(c in "ABCD" for c in answer) and answer == "".join(sorted(answer)) and answer != ""

    @staticmethod
    def validate_tf(answer: str) -> bool:
        return answer in {"A", "B"}

    @staticmethod
    def validate(answer: str, answer_format: str) -> str:
        validators = {
            "mcq": AnswerValidator.validate_mcq,
            "multi": AnswerValidator.validate_multi,
            "tf": AnswerValidator.validate_tf,
        }
        validator = validators.get(answer_format)
        if validator and validator(answer):
            return answer
        raise ValueError(f"Invalid answer '{answer}' for format '{answer_format}'")


class _HTMLTextExtractor(HTMLParser):
    """Small stdlib HTML-to-text helper for raw regulatory documents."""

    def __init__(self):
        super().__init__()
        self._skip_depth = 0
        self._parts = []

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style", "noscript"}:
            self._skip_depth += 1
        if tag in {"br", "p", "div", "section", "article", "tr", "li", "h1", "h2", "h3", "h4"}:
            self._parts.append("\n")

    def handle_endtag(self, tag):
        if tag in {"script", "style", "noscript"} and self._skip_depth:
            self._skip_depth -= 1
        if tag in {"p", "div", "section", "article", "tr", "li", "h1", "h2", "h3", "h4"}:
            self._parts.append("\n")

    def handle_data(self, data):
        if not self._skip_depth:
            self._parts.append(data)

    def text(self) -> str:
        text = "".join(self._parts)
        return re.sub(r"\n{3,}", "\n\n", text).strip()


class FinancialQAAgent:
    """金融长文本问答 Agent（Baseline No-Tool 版）"""

    def __init__(self, config: Optional[Dict] = None):
        self.config = config or load_config()
        self.context_manager = ContextManager(
            max_chars=self.config.get("model", {}).get("max_context_tokens", 320000),
            max_doc_chars=4000,
        )
        self.prompt_builder = PromptBuilder()
        self.memory = MemoryState()
        retrieval_cfg = self.config.get("retrieval", {})
        self.retriever = HybridGraphBM25Retriever(retrieval_cfg)
        memory_cfg = self.config.get("memory", {})
        self.memory_compressor = MemoryCompressor(
            enabled=bool(memory_cfg.get("enabled", False)),
            snip_window=int(memory_cfg.get("snip_window", 320)),
            max_snips_per_evidence=int(memory_cfg.get("max_snips_per_evidence", 3)),
            max_snip_chars=int(memory_cfg.get("max_snip_chars", 1200)),
            max_summary_items=int(memory_cfg.get("max_summary_items", 8)),
        )
        calculation_cfg = self.config.get("calculation", {})
        self.calculation_tool = PythonCalculationTool(
            enabled=bool(calculation_cfg.get("enabled", False)),
            timeout_seconds=float(calculation_cfg.get("timeout_seconds", 3.0)),
            max_code_chars=int(calculation_cfg.get("max_code_chars", 4000)),
            max_context_chars=int(calculation_cfg.get("max_context_chars", 12000)),
        )
        self._document_cache: Dict[Tuple[str, str], Tuple[str, str]] = {}

        model_cfg = self.config.get("model", {})
        self.llm = LLMClient(
            api_key=os.getenv("DASHSCOPE_API_KEY"),
            base_url=os.getenv("API_BASE_URL", model_cfg.get("api_base", "https://dashscope.aliyuncs.com/compatible-mode/v1")),
            model=os.getenv("MODEL_NAME", model_cfg.get("name", "qwen-plus")),
            temperature=model_cfg.get("temperature", 0.0),
        )

    def _read_document(self, domain: str, doc_id: str) -> str:
        cache_key = (domain, str(doc_id))
        cached = self._document_cache.get(cache_key)
        if cached:
            return cached[0]

        content = self._read_document_uncached(domain, doc_id)
        self._document_cache[cache_key] = (content, f"{domain}/{doc_id}")
        return content

    def _format_proof(self, evidence: List[Evidence]) -> List[Dict]:
        return [
            {
                "doc_id": item.doc_id,
                "source": item.source,
                "score": item.relevance_score,
                "content": item.content,
            }
            for item in evidence
        ]

    def _read_document_uncached(self, domain: str, doc_id: str) -> str:
        """读取已解析的文档内容，尝试多个数据路径"""
        mineru_roots = [
            Path(self.config["data"].get("processed_mineru_dir", "data/processed_mineru")),
            Path("data/processed_mineru"),
        ]
        for root in mineru_roots:
            text = self._read_mineru_document(root, domain, doc_id)
            if text:
                return text

        roots = [
            Path(self.config["data"].get("processed_pymupdf4llm_dir", "data/processed_pymupdf4llm")),
            Path("design-draft/data/processed_pymupdf4llm"),
            Path("data/processed_pymupdf4llm"),
        ]

        for root in roots:
            parsed_dir = root / domain / str(doc_id)
            if parsed_dir.exists():
                pages = sorted(parsed_dir.glob("page_*.md"))
                texts = []
                for page in pages:
                    try:
                        texts.append(page.read_text(encoding="utf-8"))
                    except Exception:
                        continue
                return normalize_tables_in_text("\n\n".join(texts))

            domain_dir = root / domain
            if domain_dir.exists():
                for child in domain_dir.iterdir():
                    if child.name.lstrip("0") == str(doc_id).lstrip("0"):
                        pages = sorted(child.glob("page_*.md"))
                        texts = []
                        for page in pages:
                            try:
                                texts.append(page.read_text(encoding="utf-8"))
                            except Exception:
                                continue
                        return normalize_tables_in_text("\n\n".join(texts))

        raw_text = self._read_raw_document(domain, doc_id)
        if raw_text:
            return raw_text

        return f"[文档 {doc_id} 未找到]"

    def _read_mineru_document(self, root: Path, domain: str, doc_id: str) -> str:
        """Read MinerU outputs, preferring Markdown and falling back to content_list JSON."""
        if not root.exists():
            return ""

        candidate_dirs = [root / domain / str(doc_id)]
        domain_dir = root / domain
        if domain_dir.exists():
            for child in domain_dir.iterdir():
                if child.is_dir() and child.name.lstrip("0") == str(doc_id).lstrip("0"):
                    candidate_dirs.append(child)

        seen: Set[Path] = set()
        for candidate_dir in candidate_dirs:
            if candidate_dir in seen or not candidate_dir.exists():
                continue
            seen.add(candidate_dir)

            markdown_text = self._read_markdown_tree(candidate_dir)
            if markdown_text:
                return markdown_text

            content_list_text = self._read_mineru_content_list(candidate_dir)
            if content_list_text:
                return content_list_text

        return ""

    def _read_markdown_tree(self, directory: Path) -> str:
        markdown_files = sorted(
            path
            for path in directory.rglob("*.md")
            if path.is_file() and not path.name.startswith(".")
        )
        texts = []
        for path in markdown_files:
            try:
                text = path.read_text(encoding="utf-8").strip()
            except Exception:
                continue
            if text:
                texts.append(text)
        return normalize_tables_in_text("\n\n".join(texts))

    def _read_mineru_content_list(self, directory: Path) -> str:
        json_files = sorted(directory.rglob("*content_list*.json"))
        for json_path in json_files:
            try:
                items = json.loads(json_path.read_text(encoding="utf-8"))
            except Exception:
                continue
            if not isinstance(items, list):
                continue

            parts = []
            for item in items:
                if not isinstance(item, dict):
                    continue
                page_idx = item.get("page_idx")
                prefix = f"[page {int(page_idx) + 1}] " if isinstance(page_idx, int) else ""
                item_type = str(item.get("type", "")).lower()
                text = ""
                if item_type in {"text", "title", "list"}:
                    text = str(item.get("text", "")).strip()
                elif item_type == "table":
                    text = str(item.get("table_body") or item.get("text") or "").strip()
                elif item_type in {"equation", "interline_equation", "inline_equation"}:
                    text = str(item.get("text") or item.get("latex") or "").strip()
                if text:
                    parts.append(f"{prefix}{text}")
            if parts:
                return normalize_tables_in_text("\n\n".join(parts))
        return ""

    def _read_raw_document(self, domain: str, doc_id: str) -> str:
        """Fallback for source TXT/HTML files that are not PDF parsed outputs."""
        raw_dir = Path(self.config["data"].get("raw_dir", "data/raw_dataset/raw")) / domain
        if not raw_dir.exists():
            return ""

        path = self._find_raw_path(raw_dir, str(doc_id))
        if not path:
            return ""

        suffix = path.suffix.lower()
        if suffix == ".pdf":
            return self._read_pdf_text(path)

        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            text = path.read_text(encoding="gb18030", errors="ignore")
        except Exception:
            return ""

        if suffix in {".html", ".htm"}:
            parser = _HTMLTextExtractor()
            text = normalize_tables_in_text(text)
            parser.feed(text)
            return parser.text()
        return normalize_tables_in_text(text)

    def _find_raw_path(self, raw_dir: Path, doc_id: str) -> Optional[Path]:
        """Find a raw source file by exact stem, then conservative prefix."""
        supported = {".txt", ".html", ".htm", ".md", ".pdf"}
        target = doc_id.lower()
        target_trimmed = target.lstrip("0")
        files = [
            path
            for path in raw_dir.rglob("*")
            if path.is_file() and path.suffix.lower() in supported
        ]

        for path in files:
            stem = path.stem.lower()
            if stem == target or stem.lstrip("0") == target_trimmed:
                return path

        for path in files:
            stem = path.stem.lower()
            name = path.name.lower()
            if stem.startswith(target) or name.startswith(target):
                return path

        return None

    def _read_pdf_text(self, path: Path, max_chars: int = 200_000) -> str:
        """Fast fallback PDF text extraction when Markdown preprocessing is absent."""
        try:
            import fitz
        except Exception:
            return ""

        texts = []
        total_chars = 0
        try:
            with fitz.open(path) as doc:
                for page in doc:
                    text = page.get_text("text")
                    if text:
                        texts.append(text)
                        total_chars += len(text)
                    if total_chars >= max_chars:
                        break
        except Exception:
            return ""

        return "\n\n".join(texts)

    def _load_evidence(self, question: Dict) -> List[Evidence]:
        """Load compact, option-aware evidence snippets for the question."""
        domain = question["domain"]
        doc_ids = question.get("doc_ids", [])
        full_evidence = []
        documents = []
        for doc_id in doc_ids:
            content = self._read_document(domain, doc_id)
            source = f"{domain}/{doc_id}"
            full_evidence.append(
                Evidence(
                    doc_id=str(doc_id),
                    content=content,
                    source=source,
                )
            )
            documents.append((str(doc_id), source, content))

        if not self.config.get("retrieval", {}).get("enabled", True):
            return self.memory_compressor.compress(question, full_evidence)

        chunks = self.retriever.retrieve(question, documents)
        if not chunks:
            return self.memory_compressor.compress(question, full_evidence)

        evidence = [
            Evidence(
                doc_id=chunk.doc_id,
                content=chunk.content,
                source=chunk.source,
                relevance_score=chunk.score,
            )
            for chunk in chunks
        ]
        return self.memory_compressor.compress(question, evidence)

    def answer_question(
        self,
        question: Dict,
    ) -> Tuple[str, List[Evidence], Dict]:
        """回答单个问题，返回 (答案, 证据, Token 统计)"""
        # 1. 加载证据
        evidence = self._load_evidence(question)
        calculation_evidence, calculation_usage = self.calculation_tool.run(
            self.llm,
            question,
            evidence,
        )
        if calculation_evidence:
            evidence = [calculation_evidence, *evidence]

        # 2. 构建 prompt
        prompt = self.prompt_builder.build_prompt(question, evidence, self.context_manager)
        prompt = self.context_manager.truncate(prompt)

        # 3. 调用 LLM（带重试），直接输出文本答案
        messages = [{"role": "user", "content": prompt}]
        response = self.llm.chat(messages, max_tokens=4096)

        # 检测 content_filter 或空输出，尝试缩短文档重试
        retry_count = 0
        max_retries = 2
        while (
            response.finish_reason in ("content_filter", "length")
            or not response.content.strip()
        ) and retry_count < max_retries:
            retry_count += 1
            old_max = self.context_manager.max_doc_chars
            self.context_manager.max_doc_chars = max(1000, old_max // 2)
            prompt = self.prompt_builder.build_prompt(question, evidence, self.context_manager)
            prompt = self.context_manager.truncate(prompt)
            response = self.llm.chat([{"role": "user", "content": prompt}], max_tokens=4096)
            self.context_manager.max_doc_chars = old_max

        # 4. 从结构化输出中提取答案和分析
        response_payload = self._parse_response_payload(
            response,
            question.get("answer_format", "mcq"),
        )
        answer = response_payload["answer"]

        token_usage = {
            "prompt_tokens": response.usage.prompt_tokens + calculation_usage["prompt_tokens"],
            "completion_tokens": response.usage.completion_tokens + calculation_usage["completion_tokens"],
            "total_tokens": response.usage.total_tokens + calculation_usage["total_tokens"],
            "retries": retry_count,
            "calculation_tokens": calculation_usage["total_tokens"],
            "llm_analysis": response_payload.get("analysis", ""),
            "llm_option_judgement": response_payload.get("option_judgement", {}),
            "llm_confidence": response_payload.get("confidence"),
            "llm_raw_response": response_payload.get("raw_response", ""),
        }

        return answer, evidence, token_usage

    def _parse_response_payload(self, response, answer_format: str) -> Dict:
        """Parse answer plus analysis metadata from the model response."""
        raw = (response.content or "").strip()
        payload = self._extract_json_payload(raw)
        if isinstance(payload, dict):
            answer_raw = str(payload.get("answer", "")).strip()
            answer = normalize_answer(answer_raw, answer_format)
            try:
                AnswerValidator.validate(answer, answer_format)
            except ValueError:
                answer = self._extract_answer_fallback(answer_raw or raw, answer_format)
            return {
                "answer": answer,
                "analysis": str(payload.get("analysis", "")).strip(),
                "option_judgement": payload.get("option_judgement", {}),
                "confidence": payload.get("confidence"),
                "raw_response": raw,
            }

        answer = self._parse_answer(response, answer_format)
        return {
            "answer": answer,
            "analysis": "",
            "option_judgement": {},
            "confidence": None,
            "raw_response": raw,
        }

    def _extract_json_payload(self, raw: str) -> Optional[Dict]:
        text = (raw or "").strip()
        if not text:
            return None
        match = re.search(r"```(?:json)?\s*(.*?)```", text, flags=re.S | re.I)
        if match:
            text = match.group(1).strip()
        try:
            parsed = json.loads(text)
            return parsed if isinstance(parsed, dict) else None
        except Exception:
            pass

        start = text.find("{")
        end = text.rfind("}")
        if start != -1 and end != -1 and end > start:
            try:
                parsed = json.loads(text[start : end + 1])
                return parsed if isinstance(parsed, dict) else None
            except Exception:
                return None
        return None

    def _parse_answer(self, response, answer_format: str) -> str:
        """从 LLM 响应文本中解析答案"""

        raw = (response.content or "").strip()
        answer = normalize_answer(raw, answer_format)
        try:
            AnswerValidator.validate(answer, answer_format)
            return answer
        except ValueError:
            return self._extract_answer_fallback(raw, answer_format)

    def _extract_answer_fallback(self, raw: str, answer_format: str) -> str:
        """从模型输出中暴力提取答案字母"""
        import re
        letters = "".join(sorted(set(re.findall(r"[A-D]", raw.upper()))))
        if answer_format in ("mcq", "tf"):
            for c in letters:
                if c in "ABCD":
                    return c
            return "A"  # 实在找不到，默认 A
        elif answer_format == "multi":
            return letters if letters else "A"
        return "A"

    def run(
        self,
        questions: List[Dict],
        split: str = "A",
    ) -> Dict[str, Dict]:
        """批量运行问答，返回结果字典"""
        results = {}
        for idx, question in enumerate(questions):
            qid = question["qid"]
            print(f"[{idx+1}/{len(questions)}] 处理 {qid} ...")
            try:
                answer, evidence, token_usage = self.answer_question(question)
                results[qid] = {
                    "qid": qid,
                    "answer": answer,
                    "proof": self._format_proof(evidence),
                    "domain": question.get("domain", ""),
                    "split": split,
                    **token_usage,
                }
                print(f"  → 答案: {answer} | Tokens: {token_usage['total_tokens']}")
            except Exception as e:
                print(f"  ✗ 错误: {e}")
                results[qid] = {
                    "qid": qid,
                    "answer": "",
                    "proof": [],
                    "domain": question.get("domain", ""),
                    "split": split,
                    "prompt_tokens": 0,
                    "completion_tokens": 0,
                    "total_tokens": 0,
                    "error": str(e),
                }
        return results
