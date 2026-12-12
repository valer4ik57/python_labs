import tkinter as tk
from pathlib import Path
from tkinter import ttk

from logic import find_records
from main import record_line
from storage import load_records


def main():
    path = Path(__file__).resolve().parent / "data.json"
    try:
        records = load_records(path)
    except FileNotFoundError:
        records = []
    except (OSError, ValueError) as error:
        print(f"Не удалось загрузить данные: {error}")
        return

    window = tk.Tk()
    window.title("План приготовления блюд")
    frame = ttk.Frame(window, padding=12)
    frame.grid(sticky="nsew")
    window.columnconfigure(0, weight=1)
    window.rowconfigure(0, weight=1)
    frame.columnconfigure(0, weight=1)
    frame.rowconfigure(3, weight=1)

    ttk.Label(frame, text="Поиск по названию").grid(row=0, column=0, sticky="w")
    entry = ttk.Entry(frame)
    entry.grid(row=1, column=0, sticky="ew", pady=4)
    message = ttk.Label(frame)
    message.grid(row=2, column=0, columnspan=2, sticky="w")
    results = tk.Listbox(frame, width=70, height=8)
    results.grid(row=3, column=0, columnspan=2, sticky="nsew")

    def show(selected, empty_message="Нет записей"):
        results.delete(0, tk.END)
        for record in sorted(selected, key=lambda record: record["id"]):
            results.insert(tk.END, record_line(record))
        message.config(text=f"Записей: {len(selected)}" if selected else empty_message)

    def search():
        query = entry.get().strip()
        if query:
            show(find_records(records, query), "Ничего не найдено")
        else:
            message.config(text="Введите название или его часть")

    ttk.Button(frame, text="Найти", command=search).grid(row=1, column=1, padx=(8, 0))
    ttk.Button(frame, text="Показать все", command=lambda: show(records)).grid(row=4, column=0, sticky="w", pady=(6, 0))
    show(records)
    entry.focus_set()
    window.mainloop()


if __name__ == "__main__":
    main()
