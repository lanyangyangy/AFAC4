from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any

import pandas as pd


DEFAULT_INPUT = Path(
    r"D:\AFAC4\graphrag_workspace_processed_mineru_vlm\output\documents.parquet"
)
DEFAULT_OUTPUT = Path(
    r"D:\AFAC4\graphrag_workspace_processed_mineru_vlm\output\documents.json"
)


def to_jsonable(value: Any) -> Any:
    if value is None:
        return None
    if isinstance(value, (str, int, bool)):
        return value
    if isinstance(value, float):
        return None if math.isnan(value) else value
    if isinstance(value, dict):
        return {str(key): to_jsonable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple, set)):
        return [to_jsonable(item) for item in value]
    if hasattr(value, "tolist"):
        return to_jsonable(value.tolist())
    if hasattr(value, "isoformat"):
        return value.isoformat()

    try:
        if pd.isna(value):
            return None
    except (TypeError, ValueError):
        pass

    return str(value)


def export_documents(input_path: Path, output_path: Path) -> int:
    df = pd.read_parquet(input_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8", newline="\n") as f:
        f.write("[\n")
        for index, record in enumerate(df.to_dict(orient="records")):
            if index:
                f.write(",\n")
            json.dump(
                to_jsonable(record),
                f,
                ensure_ascii=False,
                separators=(",", ":"),
            )
        f.write("\n]\n")

    return len(df)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Export GraphRAG documents.parquet to JSON."
    )
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    count = export_documents(args.input, args.output)
    print(f"Exported {count} documents")
    print(f"Input:  {args.input}")
    print(f"Output: {args.output}")


if __name__ == "__main__":
    main()
