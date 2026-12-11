import customtkinter as tk
import json

bible_file = open('bible.json')
bible_data = json.load(bible_file)


root = tk.CTk()
root.geometry('600x550')

grateful_list = []
for book in bible_data:
        if book["emotion"] == "Grateful":
            grateful_list.append(book)

grateful_index = 0

def grateful():
    global grateful_index

    result.configure(text=grateful_list[grateful_index]["text"])
    reference.configure(text=grateful_list[grateful_index]["verse"])

    grateful_index += 1

    if grateful_index == 3:
        grateful_index = 0

sad_list = []
for book in bible_data:
        if book["emotion"] == "Sad":
            sad_list.append(book)

sad_index = 0

def sad():
    global sad_index

    result.configure(text=sad_list[sad_index]["text"])
    reference.configure(text=sad_list[sad_index]["verse"])
    sad_index += 1

    if sad_index == 3:
        sad_index = 0

angry_list = []
for book in bible_data:
        if book["emotion"] == "Angry":
            angry_list.append(book)

angry_index = 0

def angry():
    global angry_index

    result.configure(text=angry_list[angry_index]["text"])
    reference.configure(text=angry_list[angry_index]["verse"])


    angry_index += 1

    if angry_index == 3:
        angry_index = 0


anxious_list = []
for book in bible_data:
        if book["emotion"] == "Anxious":
            anxious_list.append(book)
    
anxious_index = 0

def anxious():
    global anxious_index

    result.configure(text=anxious_list[anxious_index]["text"])
    reference.configure(text=anxious_list[anxious_index]["verse"])

    anxious_index += 1

    if anxious_index == 3:
        anxious_index = 0

afraid_list = []
for book in bible_data:
        if book["emotion"] == "Afraid":
            afraid_list.append(book)

afraid_index = 0

def afraid():
    global afraid_index

    result.configure(text=afraid_list[afraid_index]["text"])
    reference.configure(text=afraid_list[afraid_index]["verse"])

    afraid_index += 1

    if afraid_index == 3:
        afraid_index = 0

hopeful_list = []
for book in bible_data:
        if book["emotion"] == "Hopeful":
            hopeful_list.append(book)

hopeful_index = 0

def hopeful():
    global hopeful_index

    result.configure(text=hopeful_list[hopeful_index]["text"])
    reference.configure(text=hopeful_list[hopeful_index]["verse"])
    hopeful_index += 1

    if hopeful_index == 3:
        hopeful_index = 0

title = tk.CTkLabel(root, text='Daily Grace',
                    font=("Georgia", 32),
                    text_color="#5456A3")

question = tk.CTkLabel(root, text='How are you feeling today?',
                      font=("Georgia", 16),
                      text_color="#5969B6")

button1 = tk.CTkButton(root, text='Grateful', command=grateful,
                       fg_color="#8789BC", font=("Georgia", 18))

button2 = tk.CTkButton(root, text='Sad', command=sad,
                       fg_color="#8789BC", font=("Georgia", 18))

button3 = tk.CTkButton(root, text='Angry', command=angry,
                       fg_color="#8789BC", font=("Georgia", 18))

button4 = tk.CTkButton(root, text='Anxious', command=anxious,
                       fg_color="#8789BC", font=("Georgia", 18))

button5 = tk.CTkButton(root, text='Afraid', command=afraid,
                       fg_color="#8789BC", font=("Georgia", 18))

button6 = tk.CTkButton(root, text='Hopeful', command=hopeful,
                       fg_color="#8789BC", font=("Georgia", 18))

title.pack(pady=8)
question.pack(pady=10)
 
button1.pack(pady=5)
button2.pack(pady=5)
button3.pack(pady=5)
button4.pack(pady=5)
button5.pack(pady=5)
button6.pack(pady=5)

result = tk.CTkLabel(root, text='',
                     text_color="#4B239D",wraplength=450,font=("Georgia", 16))
result.pack(pady=5)

reference = tk.CTkLabel(root, text='',
                        text_color="#A1A3D3", font=("Georgia", 15))
reference.pack()



root.mainloop()
