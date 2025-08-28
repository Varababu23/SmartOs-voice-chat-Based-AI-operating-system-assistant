import speech_recognition as sr
import pyttsx3
from nlu import parse_command
from automation import execute_action

def start_voice_assistant():
    recognizer = sr.Recognizer()
    engine = pyttsx3.init()
    engine.say("How can I help you?")
    engine.runAndWait()

    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)
        try:
            text = recognizer.recognize_google(audio)
            print("You said:", text)
            intent = parse_command(text)
            response = execute_action(intent)
            print(response)
            engine.say(response)
            engine.runAndWait()
        except sr.UnknownValueError:
            engine.say("Sorry, I did not understand.")
            engine.runAndWait()
