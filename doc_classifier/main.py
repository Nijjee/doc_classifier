import sys
from pathlib import Path

from classifier import DocumentClassifier
from report import build_report


def process_file(file_path):
    text = Path(file_path).read_text(encoding="utf-8")
    analyzer = DocumentClassifier(text)
    grief, reason, entities = analyzer.analyze()

    report = build_report(file_path, grief, reason, entities, analyzer.marked_text)
    print(report)

    out_path = Path(file_path).with_suffix(".report.txt")
    out_path.write_text(report, encoding="utf-8")

    marked_path = Path(file_path).with_suffix(".marked.txt")
    marked_path.write_text(analyzer.marked_text, encoding="utf-8")

    print(f"Отчёт сохранён: {out_path}")
    print(f"Размеченный текст сохранён: {marked_path}")


def main():
    if len(sys.argv) < 2:
        print("Использование: python main.py <путь_к_файлу>")
        return

    path = Path(sys.argv[1])
    if not path.exists():
        print(f"Файл не найден: {path}")
        return

    process_file(path)


if __name__ == "__main__":
    main()