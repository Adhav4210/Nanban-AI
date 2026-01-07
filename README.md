# 🤍 Nanban AI

**Nanban AI** என்பது ஒரு **voice-based Tamil conversational emotional support agent**.
நீங்கள் microphone-ல் பேசலாம், Nanban உங்களோட உணர்வுகளை புரிந்து கொண்டு **pure Tamil-ல voice reply** தருவான்.

---

## 🌟 Features

* 🎙️ **Voice Input** – Keyboard வேண்டாம், பேசினா போதும்
* 🔊 **Voice Output (Tamil)** – Reply voice-ஆவே வரும்
* 🧠 **Emotion-aware Prompting** – மென்மையான, ஆதரவு நிறைந்த பதில்கள்
* 🤖 **Local LLM (Ollama)** – Internet இல்லாமலும் AI run செய்யலாம்
* 🪶 **Non-judgmental & Calm** – நண்பன் மாதிரி பேசும்

---

## 🛠 Tech Stack

* **Python 3.10+**
* **Ollama** (llama3.1:8b)
* **SpeechRecognition** – Speech to Text
* **gTTS (Google Text-to-Speech)** – Tamil Voice Output
* **PyAudio** – Microphone input

---

## 📂 Project Structure

```text
Nanban-AI/
│
├── app.py            # Main application
├── README.md         # Project documentation
├── env/              # Python virtual environment
└── requirements.txt  # Dependencies
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/<your-username>/nanban-ai.git
cd nanban-ai
```

### 2️⃣ Create & Activate Virtual Environment

```bash
python -m venv env
env\Scripts\activate   # Windows
```

### 3️⃣ Install Dependencies

```bash
pip install SpeechRecognition pyaudio gTTS playsound==1.2.2
```

> ⚠️ **PyAudio install issue (Windows)**
>
> ```bash
> pip install pipwin
> pipwin install pyaudio
> ```

---

## 🤖 Ollama Setup

1. Install Ollama: [https://ollama.com](https://ollama.com)
2. Pull the model:

```bash
ollama pull llama3.1:8b
```

3. Make sure Ollama is running:

```bash
ollama run llama3.1:8b
```

---

## ▶️ Run Nanban AI

```bash
python app.py
```

You will see:

```text
🤍 நண்பன் Voice AI தயார்
🎙️ பேசுங்க...
```

Speak through your microphone and listen to Nanban’s reply ❤️

---

## 🧠 System Prompt Philosophy

Nanban AI follows these principles:

* Always reply in **pure Tamil**
* Be kind, calm, and supportive
* No medical or psychiatric advice
* Speak like a true friend

---

## 🚀 Future Enhancements

* 📴 Offline Tamil Speech Recognition (Vosk)
* 👩 Female / Custom Tamil voices
* 🧠 Conversation memory
* 📱 Android / Desktop App
* 😊 Emotion detection

---

## 🤍 Why Nanban AI?

சில நேரம் பேச ஒரு மனிதன் இல்லாம இருக்கலாம்.
அந்த நேரத்துக்கு ஒரு **அமைதியான நண்பன்** போல இருக்கவே Nanban AI.

---

## 📜 License

MIT License – Free to use, modify, and share.

---

## 🙌 Author

**Adhav**
AI & Python Developer

> If this project helped you, give it a ⭐ on GitHub!
