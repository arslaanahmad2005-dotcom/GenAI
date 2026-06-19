import google.generativeai as genai
import speech_recognition as sr
from gtts import gTTS
import pygame
import os
import time
import re

# =====================================
# PASTE YOUR GEMINI API KEY HERE
# =====================================
API_KEY = "YOUR_API_KEY_HERE"

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

pygame.mixer.init()

chat_history = []

def clean_text(text):
    text = re.sub(r'\*+', '', text)
    text = re.sub(r'[#_`~|<>[\]{}]', '', text)
    return text.strip()

def speak(text):
    try:
        text = str(text)

        print("\nFriday:", text)

        tts = gTTS(text=text, lang="en")

        filename = "friday_voice.mp3"

        tts.save(filename)

        pygame.mixer.music.load(filename)

        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            time.sleep(0.1)

        pygame.mixer.music.unload()

        os.remove(filename)

    except Exception as e:
        print("Voice Error:", e)

def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:

        print("\nListening...")

        recognizer.adjust_for_ambient_noise(source, duration=1)

        audio = recognizer.listen(source)

    try:
        query = recognizer.recognize_google(audio)

        print("You:", query)

        return query

    except:
        return ""

def ask_friday(user_input):

    chat_history.append(f"User: {user_input}")

    conversation = "\n".join(chat_history[-10:])

    prompt = f"""
    You are Friday.

    Speak naturally.

    Always answer in English.

    Do not use markdown.

    Do not use bullet points.

    Do not use emojis.

    Keep responses suitable for voice conversation.

    Conversation:

    {conversation}

    Friday:
    """

    response = model.generate_content(prompt)

    answer = clean_text(response.text)

    chat_history.append(f"Friday: {answer}")

    return answer

speak("Hello Arslaan. I am Friday. How can I help you today?")

while True:

    query = listen()

    if not query:
        continue

    if query.lower() in [
        "exit",
        "quit",
        "stop",
        "goodbye",
        "bye friday"
    ]:

        speak("Goodbye Arslaan. Have a wonderful day.")

        break

    reply = ask_friday(query)

    speak(reply)