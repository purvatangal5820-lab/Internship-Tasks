import speech_recognition as sr
import pyttsx3
import requests
import datetime
import time

WEATHER_API_KEY = "96a3dc3dd8a324705f1807bdadc0769c"
NEWS_API_KEY = "48c34d9621994741826b85928dfc0a68"
CITY = "Pune"

engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        return r.recognize_google(audio).lower()
    except:
        return ""

def weather():
    url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={WEATHER_API_KEY}&units=metric"
    data = requests.get(url).json()
    if "main" in data:
        speak(f"Temperature is {data['main']['temp']} degree Celsius")

def news():
    url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={NEWS_API_KEY}"
    data = requests.get(url).json()
    speak("Top news headlines")
    for article in data["articles"][:5]:
        speak(article["title"])

def assistant():
    speak("Hello, I am your assistant")
    while True:
        cmd = listen()
        if "weather" in cmd:
            weather()
        elif "news" in cmd:
            news()
        elif "time" in cmd:
            speak(datetime.datetime.now().strftime("%H:%M"))
        elif "exit" in cmd:
            speak("Goodbye")
            break

assistant()
