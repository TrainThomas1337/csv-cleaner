from csv_cleaner.cleaner import normalize_headers, clean_rows


def test_normalize_headers():
    assert normalize_headers([" Name ", "AGE", "City Name"]) == ["name", "age", "city_name"]


def test_clean_rows_removes_empty_and_duplicates():
    rows = [
        {"name": "Anton", "age": "20"},
        {"name": "Anton", "age": "20"},   # дубликат
        {"name": "", "age": ""},           # пустая
        {"name": "Maria", "age": "25"},
    ]
    result = clean_rows(rows)
    assert len(result) == 2
    assert result[0]["name"] == "Anton"
    assert result[1]["name"] == "Maria"