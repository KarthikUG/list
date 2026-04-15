from tkinter import *

tasks = []   # LIST

def add_task():
    task = entry.get()
    if task != "":
        tasks.append(task)
        listbox.insert(END, task)
        entry.delete(0, END)
        status.set("Task Added!")
    else:
        status.set("Enter a task!")

def delete_task():
    try:
        index = listbox.curselection()[0]
        listbox.delete(index)
        tasks.pop(index)
        status.set("Task Deleted!")
    except:
        status.set("Select a task!")

def show_tasks():
    status.set(f"Total Tasks: {len(tasks)}")

root = Tk()
root.title("List Task Manager")
root.geometry("350x400")
root.configure(bg="lightyellow")

Label(root, text="Task Manager", font=("Arial", 16), bg="lightyellow").pack(pady=10)

entry = Entry(root, width=30)
entry.pack(pady=5)

Button(root, text="Add Task", command=add_task, bg="lightgreen").pack(pady=5)

listbox = Listbox(root, width=40, height=10)
listbox.pack(pady=10)

Button(root, text="Delete Task", command=delete_task, bg="orange").pack(pady=5)
Button(root, text="Show Count", command=show_tasks, bg="lightblue").pack(pady=5)

status = StringVar()
Label(root, textvariable=status, bg="lightyellow").pack(pady=10)

root.mainloop()