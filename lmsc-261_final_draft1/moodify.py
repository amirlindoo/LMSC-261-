import customtkinter as ctk
import csv
import random

app = ctk.CTk()
app.title("Moodify")
app.geometry("400x400")

songs = []

with open("songs.csv", "r") as file:
    reader = csv.DictReader(file)

    for song in reader:
        songs.append(song)

def recommend_song():
    mood = mood_menu.get()
    genre = genre_menu.get()

    matches = []

    for song in songs:
        if song["mood"] == mood and song["genre"] == genre:
            matches.append(song)

    if matches:
        song = random.choice(matches)
        result.configure(text=song["title"] + " - " + song["artist"])
    else:
        result.configure(text="No matching songs!")

title = ctk.CTkLabel(app, text="Moodify", font=("Arial", 30))
title.pack(pady=20)

mood_menu = ctk.CTkOptionMenu(app, values=["Chill", "Dreamy", "Energetic"])
mood_menu.pack(pady=10)

genre_menu = ctk.CTkOptionMenu(app, values=["R&B", "Hip-Hop", "Rock"])
genre_menu.pack(pady=10)

button = ctk.CTkButton(app, text="Recommend Song", command=recommend_song)
button.pack(pady=20)

result = ctk.CTkLabel(app, text="Your song will appear here!")
result.pack(pady=10)

app.mainloop()
