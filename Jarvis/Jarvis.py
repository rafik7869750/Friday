import speech_recognition as sr
import pyttsx3
from openai import OpenAI

# === INIT AI Client ===
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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"
)

# === INIT TTS ENGINE ===
engine = pyttsx3.init()
engine.setProperty('rate', 170)  # Speaking speed

def speak(text):
    """Make Jarvis speak"""
    print("JARVIS:", text)
    engine.say(text)
    engine.runAndWait()

# === GET USER VOICE ===
def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source)

        try:
            command = recognizer.recognize_google(audio)
            print("You:", command)
            return command.lower()
        except sr.UnknownValueError:
            return ""
        except sr.RequestError:
            speak("Sorry, I can't connect to the internet.")
            return ""

# === GET RESPONSE FROM OPENROUTER ===
def ask_jarvis(prompt):
    try:
        response = client.chat.completions.create(
            model="mistralai/mistral-7b-instruct",  # You can change this to another model
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print("API Error:", e)
        return "Sorry, I couldn't process that."

# === MAIN LOOP ===
def jarvis_loop():
    speak("Hello, I am Jarvis. How can I help you?")
    while True:
        command = listen()

        if not command:
            continue

        if "stop jarvis" in command:
            speak("Goodbye, shutting down.")
            break

        response = ask_jarvis(command)
        speak(response)

# === RUN ===
if __name__ == "__main__":
    jarvis_loop()
  
