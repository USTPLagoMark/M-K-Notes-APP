from tkinter import *
from tkinter import messagebox, simpledialog
import random

root = Tk()
root.title("M&K Notes")
root.geometry("700x500")
root.config(bg="#1e1e1e")
icon = PhotoImage(file="icon.png")
root.iconphoto(True, icon)

notes = []

quotes = [
    "Padayon! Trailblaizers",
]

title = Label(
    root,
    text="M&K Notes",
    font=("Arial", 18, "bold"),
    bg="#1e1e1e",
    fg="green"
)
title.pack(pady=8)

main_frame = Frame(root, bg="#1e1e1e")
main_frame.pack(fill=BOTH, expand=True)

left_frame = Frame(main_frame, bg="#2b2b2b", width=220)
left_frame.pack(side=LEFT, fill=Y, padx=10, pady=10)

saved_label = Label(
    left_frame,
    text="Saved Notes",
    bg="#2b2b2b",
    fg="white",
    font=("Arial", 12, "bold")
)
saved_label.pack(pady=5)

listbox = Listbox(
    left_frame,
    width=25,
    height=20,
    bg="#3a3a3a",
    fg="white",
    font=("Arial", 10)
)
listbox.pack(padx=10, pady=10)

right_frame = Frame(main_frame, bg="#1e1e1e")
right_frame.pack(side=RIGHT, fill=BOTH, expand=True)

quote_frame = Frame(right_frame, bg="#2b2b2b", height=60)
quote_frame.pack(fill=X, padx=10, pady=(10, 5))

quote_title = Label(
    quote_frame,
    text="Daily Quote",
    bg="#2b2b2b",
    fg="white",
    font=("Arial", 11, "bold")
)
quote_title.pack(pady=5)

quote_label = Label(
    quote_frame,
    text=random.choice(quotes),
    bg="#2b2b2b",
    fg="red",
    font=("Arial", 12)
)
quote_label.pack(pady=5)

write_frame = Frame(right_frame, bg="#2b2b2b")
write_frame.pack(fill=BOTH, expand=True, padx=10, pady=(5, 5))

write_label = Label(
    write_frame,
    text="Write Notes",
    bg="#2b2b2b",
    fg="white",
    font=("Arial", 12, "bold")
)
write_label.pack(pady=5)

text = Text(
    write_frame,
    height=30,
    width=150,
    bg="#3a3a3a",
    fg="white",
    insertbackground="white",
    font=("Arial", 11)
)
text.pack(padx=10, pady=5)

button_frame = Frame(write_frame, bg="#2b2b2b")
button_frame.pack(pady=8)

about_frame = Frame(right_frame, bg="#2b2b2b", height=50)
about_frame.pack(fill=X, padx=10, pady=(5, 10))

about_title = Label(
    about_frame,
    text="About",
    bg="#2b2b2b",
    fg="white",
    font=("Arial", 11, "bold")
)
about_title.pack(pady=3)

about_label = Label(
    about_frame,
    text="Created by students from R10 Mark & Kent",
    bg="#2b2b2b",
    fg="gray",
    font=("Arial", 9)
)
about_label.pack(pady=3)

# FUNCTIONS

def save_note():
    note = text.get("1.0", END).strip()

    if note == "":
        messagebox.showwarning("Warning", "Write something first")
    else:
        notes.append(note)
        listbox.insert(END, "Note " + str(len(notes)))
        text.delete("1.0", END)


def show_note(event):
    selected = listbox.curselection()

    if selected:
        index = selected[0]
        text.delete("1.0", END)
        text.insert(END, notes[index])


def delete_note():
    selected = listbox.curselection()

    if selected:
        index = selected[0]
        listbox.delete(index)
        notes.pop(index)
        text.delete("1.0", END)


def rename_note():
    selected = listbox.curselection()

    if selected:
        index = selected[0]

        new_name = simpledialog.askstring("Rename Note", "Enter new note name:")

        if new_name:
            listbox.delete(index)
            listbox.insert(index, new_name)
            notes[index] = new_name


# BUTTONS

save_btn = Button(
    button_frame,
    text="Save",
    width=10,
    bg="#444",
    fg="white",
    command=save_note
)
save_btn.grid(row=0, column=0, padx=5)

delete_btn = Button(
    button_frame,
    text="Delete",
    width=10,
    bg="#444",
    fg="white",
    command=delete_note
)
delete_btn.grid(row=0, column=1, padx=5)

clear_btn = Button(
    button_frame,
    text="Clear",
    width=10,
    bg="#444",
    fg="white",
    command=lambda: text.delete("1.0", END)
)
clear_btn.grid(row=0, column=2, padx=5)

rename_btn = Button(
    button_frame,
    text="Rename",
    width=10,
    bg="#444",
    fg="white",
    command=rename_note
)
rename_btn.grid(row=0, column=3, padx=5)

listbox.bind("<<ListboxSelect>>", show_note)

root.mainloop()