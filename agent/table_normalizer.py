"""Normalize MinerU HTML tables into retrieval-friendly Markdown/text."""

from __future__ import annotations

import html
import re
from dataclasses import dataclass
from html.parser import HTMLParser
from typing import Any


TABLE_RE = re.compile(r"<table\b.*?</table>", flags=re.I | re.S)
TABLE_TAG_RE = re.compile(r"<\s*/?\s*(?:table|tr|td|th)\b", flags=re.I)
ROW_FRAGMENT_RE = re.compile(r"(?:<tr\b[^>]*>.*?</tr>\s*)+", flags=re.I | re.S)
CELL_FRAGMENT_RE = re.compile(
    r"(?:(?:<t[dh]\b[^>]*>.*?</t[dh]>)\s*){2,}",
    flags=re.I | re.S,
)


@dataclass
class _Cell:
    text: str
    colspan: int = 1
    rowspan: int = 1


class _TableParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.rows: list[list[_Cell]] = []
        self._current_row: list[_Cell] | None = None
        self._current_cell_parts: list[str] | None = None
        self._current_cell_attrs: dict[str, Any] = {}

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        if tag == "tr":
            if self._current_row is not None and any(
                cell.text.strip() for cell in self._current_row
            ):
                self.rows.append(self._current_row)
            self._current_row = []
            return
        if tag in {"td", "th"}:
            if self._current_row is None:
                self._current_row = []
            self._current_cell_parts = []
            self._current_cell_attrs = {key.lower(): value for key, value in attrs}
            return
        if tag == "br" and self._current_cell_parts is not None:
            self._current_cell_parts.append(" ")

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag in {"td", "th"} and self._current_cell_parts is not None:
            text = _clean_cell_text("".join(self._current_cell_parts))
            self._current_cell_parts = None
            if self._current_row is None:
                self._current_row = []
            if self._current_row is not None:
                self._current_row.append(
                    _Cell(
                        text=text,
                        colspan=_safe_span(self._current_cell_attrs.get("colspan")),
                        rowspan=_safe_span(self._current_cell_attrs.get("rowspan")),
                    )
                )
            return
        if tag == "tr" and self._current_row is not None:
            self.rows.append(self._current_row)
            self._current_row = None
        if tag == "table" and self._current_row is not None:
            self.rows.append(self._current_row)
            self._current_row = None

    def handle_data(self, data: str) -> None:
        if self._current_cell_parts is not None:
            self._current_cell_parts.append(data)

    def close(self) -> None:
        super().close()
        if self._current_cell_parts is not None:
            text = _clean_cell_text("".join(self._current_cell_parts))
            if self._current_row is None:
                self._current_row = []
            self._current_row.append(
                _Cell(
                    text=text,
                    colspan=_safe_span(self._current_cell_attrs.get("colspan")),
                    rowspan=_safe_span(self._current_cell_attrs.get("rowspan")),
                )
            )
            self._current_cell_parts = None
        if self._current_row is not None:
            if any(cell.text.strip() for cell in self._current_row):
                self.rows.append(self._current_row)
            self._current_row = None


def normalize_tables_in_text(text: str, max_kv_lines_per_table: int = 120) -> str:
    """Replace HTML tables with Markdown tables and key-value lines."""
    if not text or not TABLE_TAG_RE.search(text):
        return text

    def replace(match: re.Match[str]) -> str:
        raw_table = _repair_table_html(match.group(0))
        rows = _parse_table(raw_table)
        if not rows:
            return match.group(0)
        return _format_table_block(rows, max_kv_lines_per_table=max_kv_lines_per_table)

    normalized = TABLE_RE.sub(replace, text)
    normalized = _normalize_incomplete_tables(
        normalized,
        max_kv_lines_per_table=max_kv_lines_per_table,
    )
    normalized = _normalize_tableless_row_fragments(
        normalized,
        max_kv_lines_per_table=max_kv_lines_per_table,
    )
    return _normalize_tableless_cell_fragments(
        normalized,
        max_kv_lines_per_table=max_kv_lines_per_table,
    )


def _normalize_incomplete_tables(text: str, max_kv_lines_per_table: int) -> str:
    """Normalize chunk-tail tables that were split before their closing tag."""
    result = text
    search_from = 0
    while True:
        lower = result.lower()
        start = lower.find("<table", search_from)
        if start < 0:
            return result

        tail = result[start:]
        tail_lower = tail.lower()
        close_at = tail_lower.find("</table>")
        if close_at >= 0:
            search_from = start + close_at + len("</table>")
            continue

        last_row_end = tail_lower.rfind("</tr>")
        if last_row_end < 0:
            return result

        table_end = last_row_end + len("</tr>")
        raw_table = _repair_table_html(tail[:table_end] + "</table>")
        rows = _parse_table(raw_table)
        if not rows:
            search_from = start + len("<table")
            continue

        replacement = _format_table_block(
            rows,
            max_kv_lines_per_table=max_kv_lines_per_table,
        )
        result = result[:start] + replacement + tail[table_end:]
        search_from = start + len(replacement)


def _normalize_tableless_row_fragments(
    text: str,
    max_kv_lines_per_table: int,
) -> str:
    """Normalize row fragments like <tr><td>...</td></tr> without <table>."""

    def replace(match: re.Match[str]) -> str:
        raw_table = f"<table>{_repair_table_html(match.group(0))}</table>"
        rows = _parse_table(raw_table)
        if not rows:
            return match.group(0)
        return _format_table_block(rows, max_kv_lines_per_table=max_kv_lines_per_table)

    return ROW_FRAGMENT_RE.sub(replace, text)


def _normalize_tableless_cell_fragments(
    text: str,
    max_kv_lines_per_table: int,
) -> str:
    """Normalize naked cell fragments like <td>A</td><td>B</td>."""

    def replace(match: re.Match[str]) -> str:
        raw_table = f"<table><tr>{_repair_table_html(match.group(0))}</tr></table>"
        rows = _parse_table(raw_table)
        if not rows:
            return match.group(0)
        return _format_table_block(rows, max_kv_lines_per_table=max_kv_lines_per_table)

    return CELL_FRAGMENT_RE.sub(replace, text)


def _repair_table_html(value: str) -> str:
    value = value.replace("</td>tr>", "</td></tr>")
    value = value.replace("</th>tr>", "</th></tr>")
    value = re.sub(r"(?i)</td>\s*tr\s*>", "</td></tr>", value)
    value = re.sub(r"(?i)</th>\s*tr\s*>", "</th></tr>", value)
    value = re.sub(r"(?i)<\s*tr\s*>", "<tr>", value)
    return value


def _parse_table(raw_table: str) -> list[list[str]]:
    parser = _TableParser()
    try:
        parser.feed(raw_table)
        parser.close()
    except Exception:
        return []
    return _expand_spans(parser.rows)


def _expand_spans(raw_rows: list[list[_Cell]]) -> list[list[str]]:
    rows: list[list[str]] = []
    pending: dict[int, list[Any]] = {}

    for raw_row in raw_rows:
        row: list[str] = []
        col = 0
        for cell in raw_row:
            col = _consume_pending(row, col, pending)
            for offset in range(cell.colspan):
                row.append(cell.text)
                if cell.rowspan > 1:
                    pending[col + offset] = [cell.text, cell.rowspan - 1]
            col += cell.colspan
        _consume_pending(row, col, pending)
        if any(item.strip() for item in row):
            rows.append(row)

    width = max((len(row) for row in rows), default=0)
    return [row + [""] * (width - len(row)) for row in rows]


def _consume_pending(row: list[str], col: int, pending: dict[int, list[Any]]) -> int:
    while col in pending:
        text, remaining = pending[col]
        row.append(str(text))
        remaining = int(remaining) - 1
        if remaining <= 0:
            del pending[col]
        else:
            pending[col] = [text, remaining]
        col += 1
    return col


def _format_table_block(rows: list[list[str]], max_kv_lines_per_table: int) -> str:
    markdown = _to_markdown_table(rows)
    kv_lines = _to_key_value_lines(rows, max_lines=max_kv_lines_per_table)
    parts = ["\n\n[表格]", markdown]
    if kv_lines:
        parts.append("[表格键值对]\n" + "\n".join(kv_lines))
    parts.append("[/表格]\n")
    return "\n\n".join(parts)


def _to_markdown_table(rows: list[list[str]]) -> str:
    if not rows:
        return ""
    header = rows[0]
    body = rows[1:] if len(rows) > 1 else []
    lines = [
        "| " + " | ".join(_escape_md_cell(cell) for cell in header) + " |",
        "| " + " | ".join("---" for _ in header) + " |",
    ]
    for row in body:
        lines.append("| " + " | ".join(_escape_md_cell(cell) for cell in row) + " |")
    return "\n".join(lines)


def _to_key_value_lines(rows: list[list[str]], max_lines: int) -> list[str]:
    if not rows:
        return []
    lines: list[str] = []

    if all(len([cell for cell in row if cell.strip()]) <= 2 for row in rows):
        for row in rows:
            cells = [cell.strip() for cell in row if cell.strip()]
            if len(cells) == 2:
                lines.append(f"{cells[0]}：{cells[1]}")
            if len(lines) >= max_lines:
                return lines
        return lines

    header = rows[0]
    for row in rows[1:]:
        row_label = row[0].strip() if row else ""
        for index, value in enumerate(row[1:], start=1):
            value = value.strip()
            column = header[index].strip() if index < len(header) else ""
            if not value or not column:
                continue
            prefix = f"{row_label} - " if row_label else ""
            lines.append(f"{prefix}{column}：{value}")
            if len(lines) >= max_lines:
                return lines
    return lines


def _clean_cell_text(value: str) -> str:
    value = html.unescape(value or "")
    value = re.sub(r"\s+", " ", value)
    return value.strip()


def _escape_md_cell(value: str) -> str:
    return _clean_cell_text(value).replace("|", "\\|")


def _safe_span(value: Any) -> int:
    try:
        return max(1, min(20, int(value or 1)))
    except Exception:
        return 1
