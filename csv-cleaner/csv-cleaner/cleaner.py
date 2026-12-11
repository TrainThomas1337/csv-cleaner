import csv
from pathlib import Path


def normalize_headers(headers: list[str]) -> list[str]:
    """Приводит заголовки к нижнему регистру, убирает пробелы, заменяет пробелы на _."""
    return [h.strip().lower().replace(" ", "_") for h in headers]


def clean_rows(rows: list[dict]) -> list[dict]:
    """Убирает пустые строки и дубликаты."""
    seen = set()
    cleaned = []
    for row in rows:
        # пропускаем полностью пустые строки
        if not any(v.strip() for v in row.values() if v):
            continue
        key = tuple(sorted(row.items()))
        if key in seen:
            continue
        seen.add(key)
        cleaned.append(row)
    return cleaned


def process_csv(input_path: str, output_path: str) -> dict:
    """Читает CSV, чистит, сохраняет результат. Возвращает статистику."""
    input_file = Path(input_path)
    if not input_file.exists():
        raise FileNotFoundError(f"Файл не найден: {input_path}")

    with input_file.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise ValueError("CSV пустой или без заголовков")
        rows = list(reader)
        headers = normalize_headers(reader.fieldnames)

    # ключи 
    normalized_rows = []
    for row in rows:
        new_row = {}
        for old_key, value in row.items():
            if old_key is None:
                continue
            new_key = old_key.strip().lower().replace(" ", "_")
            new_row[new_key] = (value or "").strip()
        normalized_rows.append(new_row)

    cleaned = clean_rows(normalized_rows)

    output_file = Path(output_path)
    with output_file.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(cleaned)

    return {
        "input_rows": len(rows),
        "output_rows": len(cleaned),
        "removed": len(rows) - len(cleaned),
        "headers": headers,
    }