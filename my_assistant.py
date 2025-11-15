import datetime
import webbrowser
import os
import random

print("=== Python Assistant Started ===")
print("Type 'help' to see all commands.\n")

while True:
    command = input("You: ").lower()

    # 1. Hello
    if command == "hello":
        print("Assistant: Hello! How can I help you?")

    # 2. Your name
    elif command == "your name":
        print("Assistant: I am your Python assistant.")

    # 3. Time
    elif command == "time":
        t = datetime.datetime.now().strftime("%I:%M %p")
        print("Assistant:", t)

    # 4. Date
    elif command == "date":
        d = datetime.datetime.now().strftime("%d %B %Y")
        print("Assistant:", d)

    # 5. Open YouTube
    elif command == "open youtube":
        print("Assistant: Opening YouTube...")
        webbrowser.open("https://youtube.com")

    # 6. Open Google
    elif command == "open google":
        print("Assistant: Opening Google...")
        webbrowser.open("https://google.com")

    # 7. Open Instagram
    elif command == "open instagram":
        print("Assistant: Opening Instagram...")
        webbrowser.open("https://instagram.com")

    # 8. Google search
    elif command == "search":
        query = input("Assistant: What should I search? ")
        webbrowser.open(f"https://www.google.com/search?q={query}")
        print("Assistant: Searching for", query)

    # 9. Open camera (Windows)
    elif command == "open camera":
        print("Assistant: Opening camera...")
        os.system("start microsoft.windows.camera:")

    # 10. Play music
    elif command == "play music":
        music_dir = "C:\\Users\\Public\\Music"
        if os.path.exists(music_dir):
            songs = os.listdir(music_dir)
            if songs:
                os.startfile(os.path.join(music_dir, songs[0]))
                print("Assistant: Playing music...")
            else:
                print("Assistant: No songs found.")
        else:
            print("Assistant: Music folder not found.")

    # 11. Joke
    elif command == "joke":
        jokes = [
            "Why did the computer freeze? Because it left Windows open!",
            "Why was the smartphone wearing glasses? It lost its contacts!",
            "Why do programmers love dark mode? Because light attracts bugs!"
        ]
        print("Assistant:", random.choice(jokes))

    # 12. Weather (fake)
    elif command == "weather":
        print("Assistant: I cannot check realtime weather, but I hope it's nice outside!")

    # 13. Calculator addition
    elif command == "calculate":
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        print("Assistant: Result =", a + b)

    # 14. Open notepad
    elif command == "open notepad":
        print("Assistant: Opening Notepad...")
        os.system("notepad")

    # 15. Open CMD
    elif command == "open cmd":
        print("Assistant: Opening Command Prompt...")
        os.system("start cmd")

    # 16. Creator
    elif command == "creator":
        print("Assistant: I was created by you using Python.")

    # 17. Reverse text
    elif command == "reverse":
        txt = input("Enter text: ")
        print("Assistant:", txt[::-1])

    # 18. Random fact
    elif command == "fact":
        facts = [
            "Honey never spoils.",
            "Octopuses have three hearts.",
            "Bananas are berries, but strawberries are not."
        ]
        print("Assistant:", random.choice(facts))

    # 19. Open downloads folder
    elif command == "open downloads":
        print("Assistant: Opening Downloads folder...")
        os.startfile(os.path.expanduser("~/Downloads"))

    # 20. Exit
    elif command in ["exit", "quit", "stop"]:
        print("Assistant: Goodbye!")
        break

    # Help menu
    elif command == "help":
        print("""
Available Commands (20 total):
hello
your name
time
date
open youtube
open google
open instagram
search
open camera
play music
joke
weather
calculate
open notepad
open cmd
creator
reverse
fact
open downloads
exit / quit / stop
""")

    else:
        print("Assistant: Unknown command. Type 'help'.")