import os
import datetime
import pyttsx3
import speech_recognition as sr
import schedule
import threading
import time
import webbrowser


engine = pyttsx3.init()


def speak(text):
    print("🤖 Assistant:", text)
    engine.say(text)
    engine.runAndWait()


def remind_me():
    message = "Reminder: Stay focused and drink water!"
    print("🔔", message)
    speak(message)


def start_scheduler():
    schedule.every(30).minutes.do(remind_me)
    while True:
        schedule.run_pending()
        time.sleep(1)


def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎙️ Listening... Speak now.")
        audio = recognizer.listen(source)
    try:
        command = recognizer.recognize_google(audio)
        print("🗣️ You said:", command)
        return command.lower()
    except:
        print("❌ Sorry, I couldn't understand.")
        speak("Sorry, I couldn't understand.")
        return ""


def understand(command):
    if "time" in command:
        return "time"
    elif "open whatsapp" in command:
        return "open_whatsapp"
    elif "open youtube" in command:
        return "open_youtube"
    elif "open instagram" in command:
        return "open_instagram"
    elif "search youtube for" in command:
        return "search_youtube"
    elif "open" in command:
        return "open_file"
    elif "exit" in command or "quit" in command:
        return "exit"
    else:
        return "unknown"


def assistant():
    speak("Hello Daman! I am your offline assistant. Press Enter to speak. Type 'exit' to quit.")

    while True:
        user_input = input("\n🔵 Press Enter to speak, or type 'exit' to quit: ")
        if user_input.lower() == "exit":
            speak("Goodbye Daman!")
            break

        voice_command = listen()
        action = understand(voice_command)

        if action == "time":
            now = datetime.datetime.now().strftime("%H:%M:%S")
            speak("The time is " + now)

        elif action == "open_whatsapp":
            speak("Opening WhatsApp")
            webbrowser.open("https://web.whatsapp.com")

        elif action == "open_youtube":
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        elif action == "open_instagram":
            speak("Opening Instagram")
            webbrowser.open("https://www.instagram.com")

        elif action == "search_youtube":
            query = voice_command.replace("search youtube for", "").strip()
            speak(f"Searching YouTube for {query}")
            webbrowser.open(f"https://www.youtube.com/results?search_query={query}")

        elif action == "open_file":
            path = voice_command.replace("open", "").strip()
            try:
                os.startfile(path)
                speak(f"Opening {path}")
            except:
                speak("Sorry, I couldn't open that.")

        elif action == "exit":
            speak("Goodbye Daman!")
            break

        else:
            speak("Sorry, I didn't understand that.")


scheduler_thread = threading.Thread(target=start_scheduler)
scheduler_thread.daemon = True
scheduler_thread.start()


assistant()
