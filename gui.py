import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from pathlib import Path

from classifier import DocumentClassifier
from reader import read_document
from report import build_report


class ClassifierApp:
    def __init__(self, root):
        self.root = root
        self.root.title("ИИ помощник для классификации документов")
        self.root.geometry("800x600")

        self.file_path = tk.StringVar()

        self.create_widgets()

    def create_widgets(self):
        # Верхняя панель выбора файла
        frame_top = tk.Frame(self.root, pady=10)
        frame_top.pack(fill=tk.X, padx=10)

        tk.Label(frame_top, text="Файл:").pack(side=tk.LEFT)
        tk.Entry(frame_top, textvariable=self.file_path, width=60).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_top, text="Выбрать", command=self.select_file).pack(side=tk.LEFT)

        # Кнопка анализа
        tk.Button(self.root, text="Анализировать", command=self.analyze, 
                  font=("Arial", 12, "bold"), bg="#4CAF50", fg="white",
                  height=2).pack(fill=tk.X, padx=10, pady=5)

        # Область результатов
        tk.Label(self.root, text="Результат анализа:", font=("Arial", 11, "bold")).pack(anchor=tk.W, padx=10)
        
        self.result_text = scrolledtext.ScrolledText(self.root, wrap=tk.WORD, 
                                                      font=("Consolas", 10),
                                                      bg="#f5f5f5")
        self.result_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

    def select_file(self):
        path = filedialog.askopenfilename(
            title="Выберите документ",
            filetypes=[("Текстовые файлы", "*.txt"), ("Word документы", "*.docx"), ("Все файлы", "*.*")]
        )
        if path:
            self.file_path.set(path)

    def analyze(self):
        path = self.file_path.get()
        if not path:
            messagebox.showwarning("Внимание", "Сначала выберите файл")
            return

        file_path = Path(path)
        if not file_path.exists():
            messagebox.showerror("Ошибка", f"Файл не найден: {path}")
            return

        try:
            text = read_document(str(file_path))
            analyzer = DocumentClassifier(text)
            grief, reason, entities = analyzer.analyze()

            report = build_report(str(file_path), grief, reason, entities, analyzer.marked_text)

            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(tk.END, report)

            # Сохраняем отчёты
            out_path = file_path.with_suffix(".report.txt")
            out_path.write_text(report, encoding="utf-8")

            marked_path = file_path.with_suffix(".marked.txt")
            marked_path.write_text(analyzer.marked_text, encoding="utf-8")

            messagebox.showinfo("Готово", f"Гриф: {grief}\nОтчёты сохранены")

        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка при анализе:\n{str(e)}")


if __name__ == "__main__":
    root = tk.Tk()
    app = ClassifierApp(root)
    root.mainloop()