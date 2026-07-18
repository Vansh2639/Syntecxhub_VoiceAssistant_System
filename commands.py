from actions import (
    open_google,
    open_youtube,
    open_github,
    open_chrome,
    open_vscode,
    open_notepad,
    open_calculator,
    search_google,
    search_youtube,
    tell_time,
    tell_date,
    greet,
    introduce,
    thanks,
    how_are_you,
    who_made_you,
    capabilities,
    help_command,
    goodbye,
    good_morning,
    good_afternoon,
    good_evening,
    good_night,
)


def process_command(command):

    if command is None:
        return "I didn't hear anything."

    command = command.lower().strip()

    command = (
        command.replace("please", "")
        .replace("could you", "")
        .replace("can you", "")
        .replace("would you", "")
        .replace("kindly", "")
        .strip()
    )

    if command.startswith("search youtube"):

        query = command.replace("search youtube", "").replace("for", "").strip()

        if query:
            return search_youtube(query)

        return "What would you like me to search on YouTube?"

    elif command.startswith("search google"):

        query = command.replace("search google", "").replace("for", "").strip()

        if query:
            return search_google(query)

        return "What would you like me to search on Google?"

    elif command.startswith("search"):

        query = command.replace("search", "").replace("for", "").strip()

        if query:
            return search_google(query)

        return "What would you like me to search?"

    elif any(word in command for word in ["good morning"]):
        return good_morning()

    elif any(word in command for word in ["good afternoon"]):
        return good_afternoon()

    elif any(word in command for word in ["good evening"]):
        return good_evening()

    elif any(word in command for word in ["good night"]):
        return good_night()

    elif any(word in command for word in ["hello", "hi", "hey"]):
        return greet()

    elif "how are you" in command:
        return how_are_you()

    elif "who are you" in command or "introduce yourself" in command:
        return introduce()

    elif (
        "who made you" in command
        or "who created you" in command
        or "your creator" in command
    ):
        return who_made_you()

    elif (
        "what can you do" in command
        or "your capabilities" in command
        or "capabilities" in command
    ):
        return capabilities()

    elif "thank" in command:
        return thanks()

    elif "help" in command:
        return help_command()

    elif "chrome" in command or "browser" in command:
        return open_chrome()

    elif (
        "visual studio code" in command
        or "vs code" in command
        or "v s code" in command
        or "vscode" in command
    ):
        return open_vscode()

    elif "notepad" in command:
        return open_notepad()

    elif "calculator" in command or "calc" in command:
        return open_calculator()

    elif "open google" in command or command == "google":
        return open_google()

    elif "open youtube" in command or command == "youtube":
        return open_youtube()

    elif "open github" in command or command == "github":
        return open_github()

    elif "time" in command:
        return tell_time()

    elif "date" in command:
        return tell_date()

    elif command in ["bye", "goodbye", "exit", "quit", "stop", "close"]:
        return goodbye()

    return "Sorry, I don't know that command yet. " "Say help to know what I can do."
