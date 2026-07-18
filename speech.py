import speech_recognition as sr


class SpeechRecognizer:

    def __init__(self):

        self.recognizer = sr.Recognizer()

        self.recognizer.energy_threshold = 300
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.pause_threshold = 1.0
        self.recognizer.non_speaking_duration = 0.5

        self.calibrated = False

    def listen(self):

        with sr.Microphone() as source:

            if not self.calibrated:

                print("Calibrating microphone... Please stay silent.")

                self.recognizer.adjust_for_ambient_noise(source, duration=2)

                self.calibrated = True

                print("Assistant Ready.\n")

            print("Listening...")

            try:

                audio = self.recognizer.listen(source, timeout=10, phrase_time_limit=15)

                print("Recognizing...")

                command = self.recognizer.recognize_google(audio)

                command = command.lower().strip()

                print(f"You said: {command}")

                return command

            except sr.WaitTimeoutError:
                print("No speech detected.")
                return None

            except sr.UnknownValueError:
                print("Could not understand audio.")
                return None

            except sr.RequestError:
                print("Speech Recognition service unavailable.")
                return "__REQUEST_ERROR__"

            except KeyboardInterrupt:
                raise

            except Exception as e:
                print(e)
                return "__ERROR__"
