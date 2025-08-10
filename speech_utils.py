import string
from datetime import datetime
import speech_recognition as sr
from playsound import playsound
from gtts import gTTS

def speak(text):
    tts = gTTS(text=text, lang='de', slow=False)
    tts.save("audio.mp3")
    playsound('audio.mp3')

def listen_whisper():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=1)
        print("Listening...")
        audio = r.listen(source, phrase_time_limit=5)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"debug_audio_{timestamp}.wav"
    with open(filename, "wb") as f:
        f.write(audio.get_wav_data())
        print(f"Saved audio to {filename}")
    
    try:
        command = r.recognize_whisper(audio, model="base", language="de")
        print("Recognized:", command)
        command = command.strip().lower().rstrip(string.punctuation)
        return command
    except Exception as e:
        print(f"Whisper recognition error: {e}")
        return None
