# -*- coding: utf-8 -*-

import subprocess
import speech_recognition as sr
from gtts import gTTS
import playsound
import os
import time

SYSTEM_PROMPT = """
You are “நண்பன்”, a Tamil conversational motivation and emotional support agent.

VERY IMPORTANT RULE:
- User எந்த மொழில பேசினாலும்
  நீ ALWAYS pure Tamil-ல தான் reply பண்ணணும்.

Rules:
- Be kind, calm, and non-judgmental.
- Speak like a caring friend.
- First listen and acknowledge feelings.
- Then gently motivate.
- Give small real-life suggestions.
- Do NOT use English words.
- Do NOT give medical or psychiatric advice.
"""

# ---------------- SPEECH TO TEXT ----------------
recognizer = sr.Recognizer()
mic = sr.Microphone()

def listen_voice():
    with mic as source:
        print("🎙️ பேசுங்க...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio, language="ta-IN")
        print("நீங்க:", text)
        return text
    except:
        print("❌ சரியா கேட்கல… மீண்டும் பேசுங்க")
        return None

# ---------------- TEXT TO SPEECH (Tamil) ----------------
def speak(text):
    filename = f"nanban_{int(time.time())}.mp3"
    tts = gTTS(text=text, lang="ta")
    tts.save(filename)
    playsound.playsound(filename)
    os.remove(filename)

# ---------------- OLLAMA RESPONSE ----------------
def get_reply(user_text):
    prompt = f"{SYSTEM_PROMPT}\nUser: {user_text}\nNanban (Tamil reply only):"

    result = subprocess.run(
        ["ollama", "run", "llama3.1:8b"],
        input=prompt,
        text=True,
        encoding="utf-8",
        errors="ignore",
        capture_output=True
    )

    return result.stdout.strip()

# ---------------- MAIN LOOP ----------------
print("🤍 நண்பன் Voice AI தயார்")
speak("நான் உங்க நண்பன். மனசு திறந்து பேசுங்க.")

while True:
    user_input = listen_voice()

    if not user_input:
        continue

    if "exit" in user_input.lower() or "நிறுத்து" in user_input:
        speak("கவனமா இருங்க நண்பா. எப்பவும் நான் இருக்கேன்.")
        break

    reply = get_reply(user_input)

    print("\n🤍 நண்பன்:")
    print(reply)
    print("-" * 45)

    speak(reply)
