from __future__ import annotations

import json
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = PROJECT_ROOT / "graphrag_workspace_processed_mineru_vlm" / "output"


def _json_default(value):
    if hasattr(value, "tolist"):
        return value.tolist()
    if hasattr(value, "isoformat"):
        return value.isoformat()
    return str(value)


def main() -> int:
    payload = {}
    for name in [
        "documents",
        "text_units",
        "entities",
        "relationships",
        "communities",
        "community_reports",
    ]:
        path = OUTPUT_DIR / f"{name}.parquet"
        payload[name] = pd.read_parquet(path).to_dict("records") if path.exists() else []

    cache_path = OUTPUT_DIR / "retrieval_cache.json"
    cache_path.write_text(
        json.dumps(payload, ensure_ascii=False, default=_json_default),
        encoding="utf-8",
    )
    print(f"wrote {cache_path}")
    print({name: len(rows) for name, rows in payload.items()})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
