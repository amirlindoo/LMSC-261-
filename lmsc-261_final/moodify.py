import customtkinter as ctk
import csv
import random
from tkinter import filedialog

ctk.set_appearance_mode("dark")

app = ctk.CTk()
app.title("Moodify")
app.geometry("500x650")
app.configure(fg_color="#121212")

songs = []
current_song = None

# Read the song database
with open("songs.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for song in reader:
        songs.append(song)


# Randomly select and display a song
def pick_song(choices):
    global current_song

    if choices:
        available = []

        for song in choices:
            if song != current_song:
                available.append(song)

        if available:
            current_song = random.choice(available)
        else:
            current_song = random.choice(choices)

        name = name_entry.get()

        if name == "":
            name = "Music Lover"

        result.configure(
            text=f"Hey {name}!\n\n"
                 f"{current_song['title']}\n"
                 f"{current_song['artist']}\n\n"
                 f"{current_song['mood']} | {current_song['genre']}"
        )

        status.configure(text="")

    else:
        current_song = None
        result.configure(text="No matching songs!")
        status.configure(text="")


# Recommend a song based on user selections
def recommend_song():
    mood = mood_menu.get()
    genre = genre_menu.get()

    matches = []

    for song in songs:
        if song["mood"] == mood:
            if song["genre"] == genre or genre == "Any Genre":
                matches.append(song)

    pick_song(matches)


# Pick a completely random song
def surprise_me():
    pick_song(songs)


# Save the recommendation to a text file
def save_song():
    if current_song is None:
        status.configure(text="Recommend a song first!")
        return

    filename = filedialog.asksaveasfilename(
        defaultextension=".txt",
        initialfile="moodify_recommendation.txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if filename:
        with open(filename, "w", encoding="utf-8") as file:
            file.write(f"Song: {current_song['title']}\n")
            file.write(f"Artist: {current_song['artist']}\n")
            file.write(f"Mood: {current_song['mood']}\n")
            file.write(f"Genre: {current_song['genre']}\n")

        status.configure(text="Recommendation saved!")


# Application title
title = ctk.CTkLabel(
    app,
    text="MOODIFY",
    font=("Arial", 36, "bold"),
    text_color="#1DB954"
)
title.pack(pady=(20, 5))

subtitle = ctk.CTkLabel(
    app,
    text="Find your sound. Match your mood.",
    font=("Arial", 14)
)
subtitle.pack(pady=5)

# Name input
name_entry = ctk.CTkEntry(
    app,
    placeholder_text="Enter your name",
    width=280
)
name_entry.pack(pady=10)

# Mood selection
mood_label = ctk.CTkLabel(app, text="Choose your mood")
mood_label.pack()

mood_menu = ctk.CTkOptionMenu(
    app,
    values=["Chill", "Dreamy", "Energetic", "Happy", "Sad"],
    width=280,
    fg_color="#282828",
    button_color="#1DB954"
)
mood_menu.pack(pady=5)

# Genre selection
genre_label = ctk.CTkLabel(app, text="Choose your genre")
genre_label.pack()

genre_menu = ctk.CTkOptionMenu(
    app,
    values=["Any Genre", "R&B", "Hip-Hop", "Rock", "Jazz", "Pop"],
    width=280,
    fg_color="#282828",
    button_color="#1DB954"
)
genre_menu.pack(pady=5)

# Recommendation button
button = ctk.CTkButton(
    app,
    text="Recommend Song",
    command=recommend_song,
    fg_color="#1DB954",
    hover_color="#15883E",
    text_color="black",
    width=280,
    height=40
)
button.pack(pady=10)

# Random song button
surprise_button = ctk.CTkButton(
    app,
    text="Surprise Me!",
    command=surprise_me,
    fg_color="#333333",
    width=280,
    height=40
)
surprise_button.pack(pady=5)

# Display the recommendation
result = ctk.CTkLabel(
    app,
    text="Your next favorite song awaits.",
    font=("Arial", 18),
    fg_color="#242424",
    corner_radius=12,
    width=420,
    height=150,
    wraplength=400
)
result.pack(pady=15)

# Save button
save_button = ctk.CTkButton(
    app,
    text="Save Recommendation",
    command=save_song,
    fg_color="#333333",
    width=280
)
save_button.pack(pady=5)

status = ctk.CTkLabel(app, text="", text_color="#1DB954")
status.pack()

app.mainloop()
