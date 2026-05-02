import tkinter as tk
from tkinter import messagebox

from taskhub_cli import add_task, delete_task, edit_task, load_tasks


APP_TITLE = "TaskHub"


class TaskHubApp:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("520x420")
        self.root.minsize(420, 340)

        self.task_var = tk.StringVar()

        self.create_widgets()
        self.refresh_tasks()

    def create_widgets(self):
        main_frame = tk.Frame(self.root, padx=16, pady=16)
        main_frame.pack(fill=tk.BOTH, expand=True)

        title_label = tk.Label(
            main_frame,
            text="TaskHub: список завдань",
            font=("Segoe UI", 16, "bold"),
        )
        title_label.pack(anchor="w")

        input_frame = tk.Frame(main_frame)
        input_frame.pack(fill=tk.X, pady=(14, 8))

        self.task_entry = tk.Entry(input_frame, textvariable=self.task_var, font=("Segoe UI", 11))
        self.task_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.task_entry.bind("<Return>", lambda _event: self.add_selected_task())

        add_button = tk.Button(input_frame, text="Додати", width=12, command=self.add_selected_task)
        add_button.pack(side=tk.LEFT, padx=(8, 0))

        list_frame = tk.Frame(main_frame)
        list_frame.pack(fill=tk.BOTH, expand=True, pady=(6, 10))

        self.task_listbox = tk.Listbox(list_frame, font=("Segoe UI", 11), activestyle="none")
        self.task_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.task_listbox.bind("<<ListboxSelect>>", self.put_selected_task_to_entry)

        scrollbar = tk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.task_listbox.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.task_listbox.config(yscrollcommand=scrollbar.set)

        button_frame = tk.Frame(main_frame)
        button_frame.pack(fill=tk.X)

        edit_button = tk.Button(button_frame, text="Редагувати", command=self.edit_selected_task)
        edit_button.pack(side=tk.LEFT)

        delete_button = tk.Button(button_frame, text="Видалити", command=self.delete_selected_task)
        delete_button.pack(side=tk.LEFT, padx=8)

        clear_button = tk.Button(button_frame, text="Очистити поле", command=self.clear_entry)
        clear_button.pack(side=tk.LEFT)

        refresh_button = tk.Button(button_frame, text="Оновити", command=self.refresh_tasks)
        refresh_button.pack(side=tk.RIGHT)

        self.status_label = tk.Label(main_frame, text="", anchor="w", fg="#444444")
        self.status_label.pack(fill=tk.X, pady=(10, 0))

    def refresh_tasks(self):
        self.task_listbox.delete(0, tk.END)

        for index, task in enumerate(load_tasks(), start=1):
            self.task_listbox.insert(tk.END, f"{index}. {task}")

        self.update_status()

    def update_status(self):
        count = len(load_tasks())
        if count == 0:
            self.status_label.config(text="Список завдань порожній")
        elif count == 1:
            self.status_label.config(text="У списку 1 завдання")
        else:
            self.status_label.config(text=f"У списку {count} завдань")

    def get_selected_index(self):
        selected = self.task_listbox.curselection()

        if not selected:
            messagebox.showwarning(APP_TITLE, "Спочатку виберіть завдання зі списку")
            return None

        return selected[0]

    def add_selected_task(self):
        text = self.task_var.get().strip()

        if not text:
            messagebox.showwarning(APP_TITLE, "Текст завдання не може бути порожнім")
            self.task_entry.focus_set()
            return

        add_task(text)
        self.clear_entry()
        self.refresh_tasks()

    def edit_selected_task(self):
        index = self.get_selected_index()
        if index is None:
            return

        new_text = self.task_var.get().strip()
        if not new_text:
            messagebox.showwarning(APP_TITLE, "Новий текст завдання не може бути порожнім")
            self.task_entry.focus_set()
            return

        edit_task(index, new_text)
        self.clear_entry()
        self.refresh_tasks()

    def delete_selected_task(self):
        index = self.get_selected_index()
        if index is None:
            return

        task_text = load_tasks()[index]
        confirmed = messagebox.askyesno(APP_TITLE, f"Видалити завдання?\n\n{task_text}")

        if confirmed:
            delete_task(index)
            self.clear_entry()
            self.refresh_tasks()

    def put_selected_task_to_entry(self, _event=None):
        selected = self.task_listbox.curselection()
        if not selected:
            return

        task = load_tasks()[selected[0]]
        self.task_var.set(task)

    def clear_entry(self):
        self.task_var.set("")
        self.task_entry.focus_set()


def run_gui():
    root = tk.Tk()
    TaskHubApp(root)
    root.mainloop()


if __name__ == "__main__":
    run_gui()
