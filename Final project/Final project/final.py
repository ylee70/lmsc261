import customtkinter as tk
import json

bible_file = open('bible_json')
bible_data = json.load(bible_file)

print(bible_data)

root = tk.CTk()
root.geometry('600x400')

def grateful():
    print()
def sad():
    print()
def angry():
    print()
def anxious():
    print()
def afraid():
    print()      
def hopeful():
    print()

title = tk.CTkLabel(root, text='Daily Grace')
question = tk.CTkLabel(root, text='How are you feeling today?')

button1 = tk.CTkButton(root, text='Grateful', command=grateful)
button2= tk.CTkButton(root, text='Sad', command=sad)
button3 = tk.CTkButton(root, text='Angry', command=angry)
button4= tk.CTkButton(root, text='Anxious', command=anxious)
button5= tk.CTkButton(root, text='Afraid', command=afraid)
button6 = tk.CTkButton(root, text='Hopeful', command=hopeful)

title.pack()
question.pack()

button1.pack()
button2.pack()
button3.pack()
button4.pack()
button5.pack()
button6.pack()




root.mainloop()

