import customtkinter as tk
import json

bible_file = open('bible.json')
bible_data = json.load(bible_file)

print(bible_data)

root = tk.CTk()
root.geometry('600x400')

grateful_list = []
for book in bible_data:
        if book["emotion"] == "Grateful":
            grateful_list.append(book)
def grateful():
    print(grateful_list)


sad_list = []
for book in bible_data:
        if book["emotion"] == "Sad":
            sad_list.append(book)
def sad():
      print(sad_list)


angry_list = []
for book in bible_data:
        if book["emotion"] == "Angry":
            angry_list.append(book)
def angry():
    print(angry_list)


anxious_list = []
for book in bible_data:
        if book["emotion"] == "Anxious":
            anxious_list.append(book)
def anxious():
    print(anxious_list)
           
   
afraid_list = []
for book in bible_data:
        if book["emotion"] == "Afraid":
            afraid_list.append(book)
def afraid():
     print(afraid_list)
     

hopeful_list = []
for book in bible_data:
        if book["emotion"] == "Hopeful":
            hopeful_list.append(book)
def hopeful():
    print(hopeful_list)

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

