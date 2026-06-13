import tkinter as tk
from tkinter import messagebox, simpledialog
import random
def choose_backend():
    while True:
        choice = simpledialog.askstring("Выбор бэкенда", 
            "Выберите модуль:\n1 - Python\n2 - C++ (DLL)\n\nВведите 1 или 2:")
        if choice is None:
            return None
        if choice == "1":
            import module_py as module
            return module
        elif choice == "2":
            import module_cpp as module
            return module
        else:
            messagebox.showerror("Ошибка", "Неверный выбор! Введите 1 или 2.")
module = choose_backend()
if module is None:
    print("Выбор отменен пользователем")
    exit()
module.initList()
def refresh():
    listbox.delete(0, tk.END)
    for i, val in enumerate(module.to_list()):
        listbox.insert(tk.END, f"{i}: {val}")
def add():
    try:
        val = int(entry_value.get())
        module.pushBack(val)
        refresh()
    except:
        messagebox.showerror("Ошибка", "Введите число")
def insert():
    try:
        i = int(entry_index.get())
        v = int(entry_value.get())
        if not module.insertAtIndex(i, v):
            raise Exception()
        refresh()
    except:
        messagebox.showerror("Ошибка", "Некорректный индекс или значение. Может быть максимально " + str(module.getSize()))
def remove():
    try:
        i = int(entry_index.get())
        if not module.removeAtIndex(i):
            raise Exception()
        refresh()
    except:
        messagebox.showerror("Ошибка", "Некорректный индекс")
def get_val():
    try:
        i = int(entry_index.get())
        val = module.get(i)
        if val is None:
            raise Exception()
        messagebox.showinfo("Значение", str(val))
    except:
        messagebox.showerror("Ошибка", "Некорректный индекс")
def clear():
    module.clearList()
    refresh()
def toggle_random_fields():
    if random_frame.winfo_viewable():
        random_frame.pack_forget()
        btn_random_settings.config(text="Настройки случайного заполнения", bg="SystemButtonFace")
    else:
        random_frame.pack(pady=5)
        btn_random_settings.config(text="Скрыть настройки", bg="lightyellow")
def fill_random():
    try:
        count = int(entry_count.get())
        min_val = int(entry_min.get())
        max_val = int(entry_max.get())
        if min_val > max_val:
            raise Exception("Минимум больше максимума.")
        elif count < 0:
            raise Exception("Введите число больше 0.")
        for _ in range(count):
            module.pushBack(random.randint(min_val, max_val))
        refresh()
    except Exception as error:
        messagebox.showerror("Ошибка", error)
root = tk.Tk()
root.title("Двусвязный список")
root.geometry("500x600")
frame = tk.Frame(root)
frame.pack(pady=10)
tk.Label(frame, text="Значение").grid(row=0, column=0, padx=5, pady=5)
entry_value = tk.Entry(frame, width=15)
entry_value.grid(row=0, column=1, padx=5, pady=5)
tk.Label(frame, text="Индекс").grid(row=1, column=0, padx=5, pady=5)
entry_index = tk.Entry(frame, width=15)
entry_index.grid(row=1, column=1, padx=5, pady=5)
btn_frame = tk.Frame(root)
btn_frame.pack(pady=5)
tk.Button(btn_frame, text="Добавить в конец", command=add, width=15, bg="lightgreen").pack(pady=2)
tk.Button(btn_frame, text="Вставить по индексу", command=insert, width=15, bg="lightblue").pack(pady=2)
tk.Button(btn_frame, text="Удалить по индексу", command=remove, width=15, bg="lightcoral").pack(pady=2)
tk.Button(btn_frame, text="Получить элемент", command=get_val, width=15, bg="lightyellow").pack(pady=2)
tk.Button(btn_frame, text="Очистить список", command=clear, width=15, bg="lightgray").pack(pady=2)
btn_random_settings = tk.Button(root, text="Настройки случайного заполнения", command=toggle_random_fields, font=("Arial", 10, "bold"))
btn_random_settings.pack(pady=10)
random_frame = tk.Frame(root)
tk.Label(random_frame, text="Количество:").grid(row=0, column=0, padx=5, pady=5)
entry_count = tk.Entry(random_frame, width=15)
entry_count.grid(row=0, column=1, padx=5, pady=5)
entry_count.insert(0, " ") 
tk.Label(random_frame, text="Минимум:").grid(row=1, column=0, padx=5, pady=5)
entry_min = tk.Entry(random_frame, width=15)
entry_min.grid(row=1, column=1, padx=5, pady=5)
entry_min.insert(0, " ")
tk.Label(random_frame, text="Максимум:").grid(row=2, column=0, padx=5, pady=5)
entry_max = tk.Entry(random_frame, width=15)
entry_max.grid(row=2, column=1, padx=5, pady=5)
entry_max.insert(0, " ")
btn_fill_random = tk.Button(random_frame, text="Заполнить случайно", command=fill_random, bg="orange", width=20)
btn_fill_random.grid(row=3, column=0, columnspan=2, pady=10)
listbox = tk.Listbox(root, height=15, width=50)
listbox.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
info_frame = tk.Frame(root)
info_frame.pack(pady=5)
tk.Label(info_frame, text="Подсказка: нажмите 'Настройки случайного заполнения' для показа доп. полей", font=("Arial", 8), fg="gray").pack()
refresh()
root.mainloop()