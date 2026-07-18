import os
import random
import webbrowser
import subprocess
import datetime
from urllib.parse import quote


def launch_program(program_name, success_message):
    try:
        subprocess.Popen(program_name)
        return success_message
    except Exception:
        return f"Sorry, I couldn't open {program_name}."


def open_google():
    try:
        webbrowser.open("https://www.google.com")
        return "Opening Google."
    except Exception:
        return "Sorry, I couldn't open Google."


def open_youtube():
    try:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube."
    except Exception:
        return "Sorry, I couldn't open YouTube."


def open_github():
    try:
        webbrowser.open("https://github.com")
        return "Opening GitHub."
    except Exception:
        return "Sorry, I couldn't open GitHub."


def search_google(query):
    try:
        url = f"https://www.google.com/search?q={quote(query)}"
        webbrowser.open(url)
        return f"Searching Google for {query}."
    except Exception:
        return "Sorry, I couldn't perform the search."


def search_youtube(query):
    try:
        url = f"https://www.youtube.com/results?search_query={quote(query)}"
        webbrowser.open(url)
        return f"Searching YouTube for {query}."
    except Exception:
        return "Sorry, I couldn't search YouTube."


def open_chrome():
    chrome_paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    ]

    for path in chrome_paths:
        if os.path.exists(path):
            subprocess.Popen(path)
            return "Opening Chrome."

    return "Sorry, Google Chrome was not found."


def open_vscode():
    vscode_paths = [
        os.path.expandvars(r"%LocalAppData%\Programs\Microsoft VS Code\Code.exe"),
        r"C:\Program Files\Microsoft VS Code\Code.exe",
    ]

    for path in vscode_paths:
        if os.path.exists(path):
            subprocess.Popen(path)
            return "Opening Visual Studio Code."

    return "Sorry, Visual Studio Code was not found."


def open_notepad():
    return launch_program("notepad", "Opening Notepad.")


def open_calculator():
    return launch_program("calc", "Opening Calculator.")


def tell_time():
    current_time = datetime.datetime.now()
    formatted_time = current_time.strftime("%I:%M %p")
    return f"The current time is {formatted_time}."


def tell_date():
    today = datetime.datetime.now()
    formatted_date = today.strftime("%d %B %Y")
    return f"Today's date is {formatted_date}."


def greet():
    greetings = [
        "Hello! How can I help you today?",
        "Hi! What can I do for you?",
        "Hello! Nice to hear from you.",
        "Hi there! How may I assist you?",
        "Welcome back! What would you like me to do?",
    ]
    return random.choice(greetings)


def introduce():
    responses = [
        "I am your personal voice assistant created by Vansh using Python.",
        "I'm your AI voice assistant. I can open applications, search the web and answer simple commands.",
        "I am your smart voice assistant developed in Python.",
    ]
    return random.choice(responses)


def thanks():
    responses = [
        "You're welcome.",
        "Happy to help.",
        "Anytime.",
        "My pleasure.",
        "You're most welcome.",
    ]
    return random.choice(responses)


def how_are_you():
    responses = [
        "I'm doing great. Thanks for asking.",
        "I'm functioning perfectly. How about you?",
        "I'm doing well and ready to help you.",
    ]
    return random.choice(responses)


def who_made_you():
    responses = [
        "I was created by Vansh using Python.",
        "Vansh developed me as an AI voice assistant project.",
        "My developer is Vansh.",
    ]
    return random.choice(responses)


def capabilities():
    return (
        "I can open applications, search Google, search YouTube, "
        "tell the current time and date, open websites, and answer basic questions."
    )


def good_morning():
    return "Good morning! Have a wonderful day."


def good_afternoon():
    return "Good afternoon! Hope you're having a great day."


def good_evening():
    return "Good evening! How can I help you?"


def good_night():
    return "Good night! Take care."


def goodbye():
    responses = [
        "Goodbye. Have a great day.",
        "See you later.",
        "Take care. Goodbye.",
        "It was nice talking to you.",
    ]
    return random.choice(responses)


def help_command():
    return (
        "Available commands are: Open Google, Open Chrome, Open YouTube, "
        "Open GitHub, Open Visual Studio Code, Open Notepad, Open Calculator, "
        "Search Google, Search YouTube, Tell Time, Tell Date, "
        "Who are you, How are you, Who made you, Help and Exit."
    )
