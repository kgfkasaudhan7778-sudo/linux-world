import os
import SpeechRecognition as sr
import pyttsx3
import webbrowser
import matplotlib.pyplot as plt
import pywhatkit
speaker=pyttsx3.init()
mic=sr.Recognizer()
speaker.say("Welcome to krishna")
speaker.runAndWait()
with sr.Microphone() as source:
    print("Start Speaking...")
    voice= mic.listen(source)
    text=mic.recognize_google(voice)
    command = print(text)
    if"open whatsapp" in command:
        print("Opeaning whatsapp...")
        os.system("https://www.whatsapp.com/?lang=en")
    elif "send message" in text:
        print("Sending MSG....")
    pywhatkit.sendwhatmsg_instantly("+919450042146", "ram ram")
