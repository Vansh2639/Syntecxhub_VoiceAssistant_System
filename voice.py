import pyttsx3


class Speaker:

    def __init__(self):

        self.engine = pyttsx3.init()

        self.engine.setProperty("rate", 175)
        self.engine.setProperty("volume", 1.0)

        voices = self.engine.getProperty("voices")

        if len(voices) > 1:
            self.engine.setProperty("voice", voices[1].id)

    def speak(self, text):

        if not text:
            return

        print(f"Assistant: {text}")

        self.engine.say(str(text))

        self.engine.runAndWait()
