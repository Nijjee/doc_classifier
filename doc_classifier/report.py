def build_report(file_path, grief, reason, found_entities, marked_text):
    lines = [
        "=" * 60,
        "ОТЧЁТ О КЛАССИФИКАЦИИ ДОКУМЕНТА",
        "=" * 60,
        f"Файл: {file_path}",
        "",
        f"РЕКОМЕНДУЕМЫЙ ГРИФ: {grief}",
        f"Пояснение: {reason}",
        "",
    ]

    if found_entities:
        lines.append("ЧУВСТВИТЕЛЬНЫЕ ФРАГМЕНТЫ:")
        for name, fragments in found_entities.items():
            for frag in fragments:
                lines.append(f"  [{name}] {frag}")
    else:
        lines.append("Чувствительные фрагменты не найдены.")

    lines.append("")
    lines.append("ТЕКСТ С ПОДСВЕТКОЙ ФРАГМЕНТОВ:")
    lines.append(marked_text)
    lines.append("=" * 60)
    return "\n".join(lines)