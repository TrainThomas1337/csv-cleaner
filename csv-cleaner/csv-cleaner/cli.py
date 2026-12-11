import argparse
import sys
from .cleaner import process_csv


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Очистка CSV: убирает пустые строки и дубликаты, нормализует заголовки."
    )
    parser.add_argument("input", help="Путь к исходному CSV-файлу")
    parser.add_argument("-o", "--output", default="cleaned.csv", help="Путь к результату")
    args = parser.parse_args()

    try:
        stats = process_csv(args.input, args.output)
    except (FileNotFoundError, ValueError) as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        return 1

    print(f"Готово. Строк на входе: {stats['input_rows']}")
    print(f"Строк на выходе: {stats['output_rows']}")
    print(f"Удалено (пустые/дубликаты): {stats['removed']}")
    print(f"Заголовки: {', '.join(stats['headers'])}")
    print(f"Результат сохранён в: {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())