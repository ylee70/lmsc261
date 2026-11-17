import customtkinter as tk

root =tk.CTk()
root.geometry("400x400")

def file_load():
    path = filedialog.askopenfilename()
    print(path)

button = tk.CTkButton(root, text='load file', command=file_load)
button.pack()

label = tk.CTkLabel(root, text="cat")
label.pack()

root.mainloop()