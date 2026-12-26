# Text to Speech
# Install: pip install pyttsx3

import pyttsx3

engine = pyttsx3.init()
message = input("Enter text to speak: ")

engine.say(message)
engine.runAndWait()
