from pathlib import Path
import csv
import shutil


CSV_PATH = Path(r"D:\AFAC4\output\submission_a.csv")
BACKUP_PATH = CSV_PATH.with_suffix(CSV_PATH.suffix + ".bak")


def main() -> None:
    if not CSV_PATH.exists():
        raise FileNotFoundError(f"CSV not found: {CSV_PATH}")

    if not BACKUP_PATH.exists():
        shutil.copy2(CSV_PATH, BACKUP_PATH)

    with CSV_PATH.open("r", newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))

    for row in rows[1:]:
        if len(row) >= 5:
            row[2:5] = ["0", "0", "0"]

    with CSV_PATH.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerows(rows)

    print(f"Updated: {CSV_PATH}")
    print(f"Backup:  {BACKUP_PATH}")


if __name__ == "__main__":
    main()
