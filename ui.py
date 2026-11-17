import customtkinter as tk

root = tk.CTk()
root.geometry("400x400")

def button_pressed():
    global label_index
    label_index += 1
    if (label_index > 4):
        label_index = 0

    cat_sounds = ["meow", "purr", "hiss", "prow", "brrr"]
    label.configure(text=cat_sounds[label_index])

label_index = 0

button = tk.CTkButton(root, text="click me!", command=button_pressed)
button.pack()

label = tk.CTkLabel(root, text="Cat")
label.pack()

root.mainloop()