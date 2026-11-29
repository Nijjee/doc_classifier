import re
from rules import SENSITIVE_PATTERNS, PDN_ENTITIES, GRIEF_KEYWORDS


class DocumentClassifier:
    def __init__(self, text):
        self.text = text
        self.text_lower = text.lower()
        self.found_entities = {}
        self.grief = None
        self.reason = None
        self.marked_text = text

    def find_sensitive_fragments(self):
        for name, pattern in SENSITIVE_PATTERNS.items():
            matches = re.findall(pattern, self.text)
            if matches:
                self.found_entities[name] = matches
        return self.found_entities

    def highlight(self):
        marked = self.text
        for name, pattern in SENSITIVE_PATTERNS.items():
            marked = re.sub(pattern, lambda m: f"[{name}: {m.group(0)}]", marked)
        self.marked_text = marked
        return marked

    def classify(self):
        pdn_hits = [name for name in self.found_entities if name in PDN_ENTITIES]
        if pdn_hits:
            self.grief = "Персональные данные"
            self.reason = "Обнаружены персональные данные: " + ", ".join(pdn_hits)
            return self.grief

        scores = {}
        for grief, words in GRIEF_KEYWORDS.items():
            scores[grief] = sum(1 for w in words if w in self.text_lower)

        best = max(scores, key=scores.get)
        if scores[best] > 0:
            self.grief = best
            self.reason = f"Найдены маркеры грифа '{best}' ({scores[best]} совпадений)"
        else:
            self.grief = "Открытый"
            self.reason = "Чувствительные данные и маркеры грифов не обнаружены"
        return self.grief

    def analyze(self):
        self.find_sensitive_fragments()
        self.classify()
        self.highlight()
        return self.grief, self.reason, self.found_entities