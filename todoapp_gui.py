import tkinter as tk
from tkinter import ttk, messagebox

# ---------------- MAIN WINDOW ----------------
root = tk.Tk()
root.title("To-Do List Application")
root.geometry("650x650")
root.configure(bg="#f5f7fa")

tasks = []

# ---------------- FUNCTIONS ----------------

def search_task():
    query = search_entry.get().lower()
    found = False

    for i in range(task_listbox.size()):
        task = task_listbox.get(i).lower()
        if query in task:
            task_listbox.selection_clear(0, tk.END)
            task_listbox.selection_set(i)
            task_listbox.activate(i)
            found = True
            break

    if not found:
        messagebox.showinfo("Search Result", "Task not found!")

    search_entry.delete(0, tk.END)

def add_task():
    title = title_entry.get().strip()
    category = category_var.get()
    priority = priority_var.get()

    if title == "":
        messagebox.showwarning("Warning", "Task title cannot be empty!")
        return

    task = {
        "title": title,
        "category": category,
        "priority": priority,
        "completed": False
    }

    tasks.append(task)
    title_entry.delete(0, tk.END)
    update_tasks()

def delete_task():
    try:
        selected = task_list.curselection()[0]
        tasks.pop(selected)
        update_tasks()
    except:
        messagebox.showwarning("Warning", "Select a task to delete!")

def toggle_complete():
    try:
        selected = task_list.curselection()[0]
        tasks[selected]["completed"] = not tasks[selected]["completed"]
        update_tasks()
    except:
        messagebox.showwarning("Warning", "Select a task!")

def update_tasks():
    task_list.delete(0, tk.END)

    completed_count = 0

    for task in tasks:
        display_text = f"{task['title']}  ({task['category']} | {task['priority']})"

        if task["completed"]:
            display_text = "✔ " + display_text
            completed_count += 1

        task_list.insert(tk.END, display_text)

    if len(tasks) > 0:
        progress["value"] = (completed_count / len(tasks)) * 100
    else:
        progress["value"] = 0

# ---------------- UI DESIGN ----------------

title_label = tk.Label(
    root,
    text="My To-Do List",
    font=("Helvetica", 22, "bold"),
    fg="#2d89ef",
    bg="#f5f7fa"
)
title_label.pack(pady=20)

# -------- Input Form Frame --------
form_frame = tk.Frame(root, bg="#f5f7fa")
form_frame.pack(pady=10)

# Task Name Label
task_label = tk.Label(
    form_frame,
    text="Task Name",
    font=("Helvetica", 10, "bold"),
    bg="#f5f7fa"
)
task_label.grid(row=0, column=0, sticky="w", padx=10, pady=(0,5))

# Task Name Entry
title_entry = tk.Entry(form_frame, width=30, font=("Helvetica", 11))
title_entry.grid(row=1, column=0, padx=10)


# -------- Search Section --------

search_label = tk.Label(root, text="Search Task:", font=("Arial", 10, "bold"))
search_label.pack(pady=(10, 0))

search_entry = tk.Entry(root, width=30)
search_entry.pack(pady=5)

search_button = tk.Button(
    root,
    text="Search",
    command=search_task,
    bg="#2196F3",
    fg="white",
    width=15
)
search_button.pack(pady=5)

# Type of Task Label
type_label = tk.Label(
    form_frame,
    text="Type of Task",
    font=("Helvetica", 10, "bold"),
    bg="#f5f7fa"
)
type_label.grid(row=0, column=1, sticky="w", padx=10, pady=(0,5))

category_var = tk.StringVar(value="Work")
category_menu = ttk.Combobox(
    form_frame,
    textvariable=category_var,
    values=["Work", "Study", "Personal", "Health"],
    width=18
)
category_menu.grid(row=1, column=1, padx=10)

# Priority Label
priority_label = tk.Label(
    form_frame,
    text="Priority Level",
    font=("Helvetica", 10, "bold"),
    bg="#f5f7fa"
)
priority_label.grid(row=0, column=2, sticky="w", padx=10, pady=(0,5))

priority_var = tk.StringVar(value="Low")
priority_menu = ttk.Combobox(
    form_frame,
    textvariable=priority_var,
    values=["Low", "Medium", "High"],
    width=18
)
priority_menu.grid(row=1, column=2, padx=10)

# Add Button
add_btn = tk.Button(
    root,
    text="Add Task",
    width=20,
    bg="#4CAF50",
    fg="white",
    font=("Helvetica", 10, "bold"),
    command=add_task
)
add_btn.pack(pady=20)

# Task List
task_list = tk.Listbox(
    root,
    width=75,
    height=15,
    font=("Helvetica", 11),
    selectbackground="#2d89ef"
)
task_list.pack(pady=15)

# Buttons Frame
btn_frame = tk.Frame(root, bg="#f5f7fa")
btn_frame.pack()

complete_btn = tk.Button(
    btn_frame,
    text="Toggle Complete",
    width=18,
    bg="#2196F3",
    fg="white",
    font=("Helvetica", 10, "bold"),
    command=toggle_complete
)
complete_btn.grid(row=0, column=0, padx=10)

delete_btn = tk.Button(
    btn_frame,
    text="Delete Task",
    width=18,
    bg="#f44336",
    fg="white",
    font=("Helvetica", 10, "bold"),
    command=delete_task
)
delete_btn.grid(row=0, column=1, padx=10)

# Progress Bar
progress = ttk.Progressbar(root, length=450)
progress.pack(pady=20)

# ---------------- RUN APP ----------------
root.mainloop()
