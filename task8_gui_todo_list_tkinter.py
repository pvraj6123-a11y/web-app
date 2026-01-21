import tkinter as tk
from tkinter import messagebox


class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List")

        self.tasks = []

        self.entry = tk.Entry(root, width=40)
        self.entry.grid(row=0, column=0, padx=10, pady=10)

        self.add_btn = tk.Button(root, text="Add", width=10, command=self.add_task)
        self.add_btn.grid(row=0, column=1, padx=10, pady=10)

        self.listbox = tk.Listbox(root, width=55, height=12)
        self.listbox.grid(row=1, column=0, columnspan=2, padx=10, pady=5)

        self.done_btn = tk.Button(root, text="Mark Done", width=10, command=self.mark_done)
        self.done_btn.grid(row=2, column=0, padx=10, pady=10, sticky="w")

        self.remove_btn = tk.Button(root, text="Remove", width=10, command=self.remove_task)
        self.remove_btn.grid(row=2, column=0, padx=10, pady=10)

        self.clear_btn = tk.Button(root, text="Clear All", width=10, command=self.clear_all)
        self.clear_btn.grid(row=2, column=0, padx=10, pady=10, sticky="e")

    def refresh(self):
        self.listbox.delete(0, tk.END)
        for t in self.tasks:
            status = "[Done]" if t["done"] else "[ ]"
            self.listbox.insert(tk.END, f"{status} {t['text']}")

    def add_task(self):
        text = self.entry.get().strip()
        if not text:
            messagebox.showwarning("Input Error", "Task cannot be empty")
            return
        self.tasks.append({"text": text, "done": False})
        self.entry.delete(0, tk.END)
        self.refresh()

    def remove_task(self):
        selection = self.listbox.curselection()
        if not selection:
            messagebox.showinfo("Remove", "Select a task to remove")
            return
        idx = selection[0]
        self.tasks.pop(idx)
        self.refresh()

    def mark_done(self):
        selection = self.listbox.curselection()
        if not selection:
            messagebox.showinfo("Done", "Select a task to mark done")
            return
        idx = selection[0]
        self.tasks[idx]["done"] = True
        self.refresh()

    def clear_all(self):
        if not self.tasks:
            return
        if messagebox.askyesno("Clear All", "Clear all tasks?"):
            self.tasks.clear()
            self.refresh()


def main():
    root = tk.Tk()
    app = TodoApp(root)
    app.refresh()
    root.mainloop()


if __name__ == "__main__":
    main()
