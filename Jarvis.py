from openai import OpenAI
import speech_recognition as sr
import pyttsx3

# initialize the open ai code 
client = OpenAI(api_key="YOUR_API_KEY_HERE")  # Replace with your actual OpenAI API key


# 🔊 Text-to-Speech
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        audio = r.listen(source)
    try:
        text = r.recognize_google(audio)
        print("You said:", text)
        return text
    except:
        return ""

while True:
    command = listen()
    if "exit" in command.lower() or "quit" in command.lower():
        speak("Goodbye Arjun!")
        break

    if command:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": command}]
        )
        reply = response.choices[0].message.content
        print("Jarvis:", reply)
        speak(reply)
