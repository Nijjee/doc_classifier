def build_html_report(file_path, grief, reason, found_entities, marked_text):
    color_map = {
        "Паспорт РФ": "#ffcccc",
        "СНИЛС": "#ffcccc",
        "Дата рождения": "#ffcccc",
        "ИНН": "#ffcccc",
        "Телефон РФ": "#ffcccc",
        "Email": "#ffcccc",
        "Пароль или ключ": "#ffcccc",
        "Банковская карта": "#ffcccc",
    }

    html_parts = []
    html_parts.append("<!DOCTYPE html>")
    html_parts.append("<html lang='ru'>")
    html_parts.append("<head>")
    html_parts.append("<meta charset='UTF-8'>")
    html_parts.append(f"<title>Отчёт: {file_path}</title>")
    html_parts.append("<style>")
    html_parts.append("body { font-family: Arial, sans-serif; margin: 40px; }")
    html_parts.append("h1 { color: #333; }")
    html_parts.append(".grief { font-size: 1.2em; font-weight: bold; color: #0066cc; }")
    html_parts.append(".entity { padding: 2px 4px; border-radius: 3px; }")
    html_parts.append("</style>")
    html_parts.append("</head>")
    html_parts.append("<body>")
    html_parts.append("<h1>Отчёт о классификации документа</h1>")
    html_parts.append(f"<p><b>Файл:</b> {file_path}</p>")
    html_parts.append(f"<p class='grief'>Рекомендуемый гриф: {grief}</p>")
    html_parts.append(f"<p><b>Пояснение:</b> {reason}</p>")

    if found_entities:
        html_parts.append("<h2>Чувствительные фрагменты</h2>")
        html_parts.append("<ul>")
        for name, fragments in found_entities.items():
            for frag in fragments:
                html_parts.append(f"<li><b>[{name}]</b> {frag}</li>")
        html_parts.append("</ul>")

    html_parts.append("<h2>Текст с подсветкой</h2>")
    html_parts.append("<div style='background: #f9f9f9; padding: 20px; border: 1px solid #ddd;'>")

    marked_html = marked_text
    for entity_name, color in color_map.items():
        pattern = f"[{entity_name}: "
        end_pattern = "]"
        marked_html = marked_html.replace(
            pattern,
            f"<span class='entity' style='background-color: {color};'>",
        )
        marked_html = marked_html.replace(end_pattern, "</span>")

    marked_html = marked_html.replace("\n", "<br>")
    html_parts.append(marked_html)
    html_parts.append("</div>")
    html_parts.append("</body>")
    html_parts.append("</html>")

    return "\n".join(html_parts)