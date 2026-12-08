"""Возраст неоплаченных счетов."""
import argparse
import json
from pathlib import Path
from datetime import date


def analyze(data):
    totals = dict(current=0, days_1_30=0, days_31_60=0, days_61_plus=0)
    today = date.fromisoformat(data["as_of"])
    for invoice in data["invoices"]:
        days = (today - date.fromisoformat(invoice["due"])).days
        bucket = "current" if days <= 0 else "days_1_30" if days <= 30 else "days_31_60" if days <= 60 else "days_61_plus"
        totals[bucket] += max(0, invoice["total"] - invoice["paid"])
    return totals


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Путь к файлу JSON")
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8-sig"))
        result = analyze(data)
    except (OSError, ValueError, TypeError, KeyError) as exc:
        parser.exit(2, f"Ошибка входных данных: {exc}\n")
    if isinstance(result, str):
        print(result, end="" if result.endswith("\n") else "\n")
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
