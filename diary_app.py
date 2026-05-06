import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime

DATA_FILE = "data/weather_data.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_data(data):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def add_record():
    date = entry_date.get()
    temp = entry_temp.get()
    desc = entry_desc.get()
    precip = var_precip.get()

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        messagebox.showerror("Ошибка", "Дата должна быть в формате ГГГГ-ММ-ДД")
        return

    try:
        temp = float(temp)
    except ValueError:
        messagebox.showerror("Ошибка", "Температура должна быть числом")
        return

    if not desc:
        messagebox.showerror("Ошибка", "Описание не может быть пустым")
        return

    record = {"date": date, "temp": temp, "desc": desc, "precip": precip}
    data.append(record)
    save_data(data)
    update_listbox()
    clear_entries()

def update_listbox(filter_func=None):
    listbox.delete(0, tk.END)
    for rec in (filter_func(data) if filter_func else data):
        listbox.insert(tk.END, f"{rec['date']} | {rec['temp']}°C | {rec['desc']} | Осадки: {'Да' if rec['precip'] else 'Нет'}")

def filter_by_date():
    date = entry_filter_date.get()
    if not date:
        update_listbox()
        return
    update_listbox(lambda x: [r for r in x if r['date'] == date])

def filter_by_temp():
    try:
        temp = float(entry_filter_temp.get())
    except ValueError:
        messagebox.showerror("Ошибка", "Температура должна быть числом")
        return
    update_listbox(lambda x: [r for r in x if r['temp'] > temp])

def clear_entries():
    entry_date.delete(0, tk.END)
    entry_temp.delete(0, tk.END)
    entry_desc.delete(0, tk.END)
    var_precip.set(False)

# Загрузка данных
data = load_data()

# Основное окно
root = tk.Tk()
root.title("Weather Diary")
root.geometry("600x500")

# Ввод данных
tk.Label(root, text="Дата (ГГГГ-ММ-ДД):").grid(row=0, column=0, padx=5, pady=5)
entry_date = tk.Entry(root)
entry_date.grid(row=0, column=1, padx=5, pady=5)

tk.Label(root, text="Температура:").grid(row=1, column=0, padx=5, pady=5)
entry_temp = tk.Entry(root)
entry_temp.grid(row=1, column=1, padx=5, pady=5)

tk.Label(root, text="Описание:").grid(row=2, column=0, padx=5, pady=5)
entry_desc = tk.Entry(root)
entry_desc.grid(row=2, column=1, padx=5, pady=5)

var_precip = tk.BooleanVar()
tk.Checkbutton(root, text="Осадки", variable=var_precip).grid(row=3, column=0, columnspan=2, padx=5, pady=5)

tk.Button(root, text="Добавить запись", command=add_record).grid(row=4, column=0, columnspan=2, pady=10)

# Фильтрация
tk.Label(root, text="Фильтр по дате:").grid(row=5, column=0, padx=5, pady=5)
entry_filter_date = tk.Entry(root)
entry_filter_date.grid(row=5, column=1, padx=5, pady=5)
tk.Button(root, text="Фильтровать", command=filter_by_date).grid(row=5, column=2, padx=5)

tk.Label(root, text="Фильтр по температуре >:").grid(row=6, column=0, padx=5, pady=5)
entry_filter_temp = tk.Entry(root)
entry_filter_temp.grid(row=6, column=1, padx=5, pady=5)
tk.Button(root, text="Фильтровать", command=filter_by_temp).grid(row=6, column=2, padx=5)

# Список записей
listbox = tk.Listbox(root, width=80, height=15)
listbox.grid(row=7, column=0, columnspan=3, padx=5, pady=5)
update_listbox()

root.mainloop()