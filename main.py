from speech_utils import speak, listen_whisper
from weather import get_weather, WEATHER_TRANSLATIONS
from spotify_utils import play_playlist
from calendar_utils import get_icloud_events
from news_utils import get_news_from_rss
from dotenv import load_dotenv

load_dotenv()

def run_routine():
    speak("Guten Morgen!")
    desc_en, temp = get_weather("Zurich")
    if desc_en and temp is not None:
        desc_de = WEATHER_TRANSLATIONS.get(desc_en.lower(), desc_en)
        speak(f"Heute ist das Wetter {desc_de} bei {temp:.1f} Grad Celsius.")
    else:
        speak("Ich konnte das Wetter nicht abrufen.")

    speak("Möchtest Du noch etwas?")
    command = listen_whisper()

    if not command:
        speak("Ich habe dich nicht verstanden.")
        return

    if "nachrichten" in command.lower():
        speak("Hier sind die Nachrichten für heute:")  
        text = get_news_from_rss()
        print("Text:", text)
        speak(text)
    elif "musik" in command.lower():
        speak("Okay, ich spiele deine Playlist.")
        speak("Hier ist deine Playlist für heute:")
        play_playlist()
    elif "termine" in command.lower():
        speak("Hier sind deine Termine für heute:")
        events = get_icloud_events()
        print("Events:", events)
        speak(events)
    else:
        speak("Okay. Ich wünsche Dir einen schönen Tag!")

if __name__ == "__main__":
    run_routine()
