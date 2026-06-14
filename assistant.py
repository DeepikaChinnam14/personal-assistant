import pyttsx3
import datetime
import webbrowser

# Initialize the speech engine
engine = pyttsx3.init()

# Function to make assistant speak
def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# Welcome message
speak("Hello! I am your personal assistant.")

# Main loop
while True:
    command = input("Enter your command: ").lower()

    # Open YouTube
    if command == "open youtube":
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    # Open Google
    elif command == "open google":
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    # Tell current time
    elif command == "time":
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {current_time}")

    # Play music
    elif command == "play music":
        speak("Opening Spotify")
        webbrowser.open("https://open.spotify.com")

    # Assistant introduction
    elif command == "who are you":
        speak("I am a rule based personal assistant created using Python.")

    # Exit program
    elif command == "exit":
        speak("Goodbye!")
        break

    # Unknown command
    else:
        speak("Sorry, I did not understand that command.")
