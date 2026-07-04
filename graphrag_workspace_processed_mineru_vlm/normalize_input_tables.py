from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
PROJECT_ROOT = ROOT.parent
INPUT_DIR = ROOT / "input"

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from agent.table_normalizer import normalize_tables_in_text


def normalize_jsonl_file(path: Path, dry_run: bool = False) -> tuple[int, int]:
    changed = 0
    total = 0
    output_lines: list[str] = []

    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            output_lines.append(line)
            continue

        total += 1
        row = json.loads(line)
        text = row.get("text")
        if isinstance(text, str):
            normalized = normalize_tables_in_text(text)
            if normalized != text:
                row["text"] = normalized
                changed += 1
        output_lines.append(json.dumps(row, ensure_ascii=False, separators=(",", ":")))

    if changed and not dry_run:
        tmp_path = path.with_suffix(path.suffix + ".tmp")
        tmp_path.write_text("\n".join(output_lines) + "\n", encoding="utf-8")
        tmp_path.replace(path)

    return total, changed


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Normalize HTML tables in GraphRAG JSONL input shards."
    )
    parser.add_argument(
        "--input-dir",
        type=Path,
        default=INPUT_DIR,
        help="Directory containing GraphRAG input JSONL files.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Only report how many rows would change.",
    )
    args = parser.parse_args()

    input_dir = args.input_dir.resolve()
    files = sorted(input_dir.glob("*.jsonl"))
    if not files:
        raise SystemExit(f"No JSONL files found in {input_dir}")

    grand_total = 0
    grand_changed = 0
    for path in files:
        total, changed = normalize_jsonl_file(path, dry_run=args.dry_run)
        grand_total += total
        grand_changed += changed
        print(f"{path.name}: {changed}/{total} rows changed")

    mode = "would change" if args.dry_run else "changed"
    print(f"total: {grand_changed}/{grand_total} rows {mode}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
