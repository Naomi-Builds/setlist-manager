import json
import os

setlist = []

def add_track():
    global setlist
    title = input("Track title: ").strip()
    artist = input("Artist: ").strip()
    bpm = int(input("BPM: "))
    track = {"title": title, "artist": artist, "bpm": bpm}
    setlist.append(track)
    print(title + " added to your setlist!")

def view_setlist():
    global setlist
    if len(setlist) == 0:
        print("Your setlist is empty!")
    else:
        for track in setlist:
            print(track["title"] + " by " + track["artist"] + " - " + str(track["bpm"]) + " BPM")

def save_setlist():
    global setlist
    with open("setlist.json", "w") as f:
        json.dump(setlist, f)
    print("Setlist saved!")

def load_setlist():
    global setlist
    if os.path.exists("setlist.json"):
        with open("setlist.json", "r") as f:
            setlist = json.load(f)

load_setlist()

while True:
    print("\n--- DJ Setlist Manager v2 ---")
    print("1. Add a track")
    print("2. View setlist")
    print("3. Save setlist")
    print("4. Quit")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        add_track()
    elif choice == "2":
        view_setlist()
    elif choice == "3":
        save_setlist()
    elif choice == "4":
        print("See you on the dancefloor Chilli!")
        break
        



        

    