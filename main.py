from speech import SpeechRecognizer
from commands import process_command
from voice import Speaker
import random


def main():

    speaker = Speaker()

    listener = SpeechRecognizer()

    speaker.speak(
        "Hello. I am your personal voice assistant. How can I help you today?"
    )

    error_messages = [
        "Sorry, I couldn't understand that.",
        "Could you please repeat?",
        "I didn't catch that.",
        "Please speak a little more clearly.",
    ]

    while True:

        command = listener.listen()

        if command is None:

            speaker.speak(random.choice(error_messages))

            continue

        if command == "__REQUEST_ERROR__":

            speaker.speak("Speech recognition service is unavailable.")

            continue

        if command == "__ERROR__":

            speaker.speak("An unexpected error occurred.")

            continue

        response = process_command(command)

        speaker.speak(response)

        if command in [
            "bye",
            "goodbye",
            "exit",
            "quit",
            "stop",
            "close",
        ]:
            break


if __name__ == "__main__":

    try:

        main()

    except KeyboardInterrupt:

        print("\nAssistant Closed.")
