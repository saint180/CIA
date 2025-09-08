import tkinter as tk
from tkinter import ttk

def on_button_click():
    label.config(text=f"Hello, {entry.get()}!")

def on_check():
    label_check.config(text=f"Checkbutton: {check_var.get()}")

def on_radio():
    label_radio.config(text=f"Radiobutton: {radio_var.get()}")

def on_scale(val):
    label_scale.config(text=f"Scale: {val}")

def on_spinbox():
    label_spinbox.config(text=f"Spinbox: {spinbox.get()}")

root = tk.Tk()
root.geometry("400x600")
root.title("Basic Tkinter Widgets")

label = tk.Label(root, text="Label")
label.pack(pady=5)

entry = tk.Entry(root)
entry.pack(pady=5)

button = tk.Button(root, text="Click Me", command=on_button_click)
button.pack(pady=5)

check_var = tk.StringVar()
check = tk.Checkbutton(root, text="Check me", variable=check_var, onvalue="Checked", offvalue="Unchecked", command=on_check)
check.pack(pady=5)

label_check = tk.Label(root, text="Checkbutton:")
label_check.pack(pady=5)

radio_var = tk.StringVar()
radio1 = tk.Radiobutton(root, text="Option 1", variable=radio_var, value="Option 1", command=on_radio)
radio2 = tk.Radiobutton(root, text="Option 2", variable=radio_var, value="Option 2", command=on_radio)
radio1.pack(pady=5)
radio2.pack(pady=5)

label_radio = tk.Label(root, text="Radiobutton:")
label_radio.pack(pady=5)

scale = tk.Scale(root, from_=0, to=100, orient="horizontal", command=on_scale)
scale.pack(pady=5)

label_scale = tk.Label(root, text="Scale:")
label_scale.pack(pady=5)

spinbox = tk.Spinbox(root, from_=0, to=10, command=on_spinbox)
spinbox.pack(pady=5)

label_spinbox = tk.Label(root, text="Spinbox:")
label_spinbox.pack(pady=5)

combo = ttk.Combobox(root, values=["Item 1", "Item 2", "Item 3"])
combo.pack(pady=5)

text = tk.Text(root, height=5, width=30)
text.pack(pady=5)

listbox = tk.Listbox(root)
listbox.insert(1, "List item 1")
listbox.insert(2, "List item 2")
listbox.insert(3, "List item 3")
listbox.pack(pady=5)

root.mainloop()
