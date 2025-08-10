# from newsdataapi import NewsDataApiClient
# from spotipy.oauth2 import SpotifyOAuth
# from datetime import datetime, timedelta
# from caldav.elements import dav, cdav
# import speech_recognition as sr
# from playsound import playsound
# from dotenv import load_dotenv
# from gtts import gTTS
# import feedparser
# import requests
# import spotipy
# import caldav
# import string
# import os

# load_dotenv()

# WEATHER_TRANSLATIONS = {
#     "scattered clouds": "vereinzelte Wolken",
#     "overcast clouds": "bewölkt",
#     "clear sky": "klarer Himmel",
#     "few clouds": "ein paar Wolken",
#     "broken clouds": "aufgelockerte Bewölkung",
#     "shower rain": "Regenschauer",
#     "rain": "Regen",
#     "thunderstorm": "Gewitter",
#     "snow": "Schnee",
#     "mist": "Nebel"
# }

# def speak(text):
#     tts = gTTS(text=text, lang='de', slow=False)
#     tts.save("audio.mp3")
#     playsound('audio.mp3')

# def listen_whisper():
#     r = sr.Recognizer()
#     with sr.Microphone() as source:
#         # Adjust for background noise (quickly)
#         r.adjust_for_ambient_noise(source, duration=1)
#         print("Listening...")
#         audio = r.listen(source, phrase_time_limit=5)

#     # Save audio for debugging
#     timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#     filename = f"debug_audio_{timestamp}.wav"
#     with open(filename, "wb") as f:
#         f.write(audio.get_wav_data())
#         print(f"Saved audio to {filename}")
    
#     try:
#         command = r.recognize_whisper(audio, model="base", language="de")
#         print("Recognized:", command)
#         command = command.strip().lower().rstrip(string.punctuation)
#         return command
#     except Exception as e:
#         print(f"Whisper recognition error: {e}")
#         return None

# def get_weather(city):
#     api_key = os.environ.get('OPEN_WEATHER_MAP_API_KEY')
#     base_url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
#     response = requests.get(base_url)
#     data = response.json()
#     return data['weather'][0]['description'], data['main']['temp']

# def play_playlist():
#     sp_oauth = SpotifyOAuth(
#         client_id=os.environ.get('SPOTIPY_CLIENT_ID'),
#         client_secret=os.environ.get('SPOTIPY_CLIENT_SECRET'),
#         redirect_uri=os.environ.get('SPOTIPY_REDIRECT_URI'),
#         scope='user-library-read playlist-modify-private user-read-playback-state user-modify-playback-state'
#     )

#     token_info = sp_oauth.get_cached_token()
#     if not token_info or sp_oauth.is_token_expired(token_info):
#         auth_url = sp_oauth.get_authorize_url()
#         print("Please navigate here and authorize:", auth_url)
#         response = input("Enter the full URL you were redirected to: ").strip()
#         code = sp_oauth.parse_response_code(response)
#         token_info = sp_oauth.get_access_token(code, as_dict=True)

#     # Automatically refreshes if needed
#     access_token = token_info["access_token"]
#     sp = spotipy.Spotify(auth=access_token)

#     devices = sp.devices()
#     print(devices)

#     devices = sp.devices().get('devices', [])
#     if not devices:
#         print("No active Spotify devices found.")
#         return
#     device_id = devices[0]['id']  # Default to the first available device

#     playlist_uri = os.environ.get('PLAYLIST_URI')

#     playlist = sp.playlist(playlist_uri)
#     print(playlist['name'])
#     print(playlist['description'])

#     sp.shuffle(state=True, device_id=device_id)
#     sp.start_playback(device_id=device_id, context_uri=playlist_uri)
#     print("Playing Spotify playlist.")


# def get_icloud_events():
#     url = 'https://caldav.icloud.com/'
#     username = os.environ.get('APPLE_ID')
#     password = os.environ.get('APP_PASSWORD')

#     client = caldav.DAVClient(url, username=username, password=password)
#     principal = client.principal()
#     calendars = principal.calendars()

#     if not calendars:
#         return "No calendars found."

#     today = datetime.now()
#     tomorrow = today + timedelta(days=1)

#     events = []
#     for calendar in calendars:
#         results = calendar.date_search(start=today, end=tomorrow)
#         print("Results:",results)
#         for event in results:
#             summary = event.vobject_instance.vevent.summary.value
#             dt = event.vobject_instance.vevent.dtstart.value
#             events.append(f"{summary} at {dt.strftime('%H:%M')}")

#     return "\n".join(events) if events else "Du hast heute keine Termine."


# def get_news_from_rss(rss_url="https://partner-feeds.beta.20min.ch/rss/20minuten"):
#     # Step 1: Parse the RSS feed
#     feed = feedparser.parse(rss_url)

#     # Step 2: Extract entries
#     entries = feed.entries
#     if not entries:
#         print("No news articles found.")
#         return "Keine Nachrichten gefunden."

#     # Step 3: Compile text for TTS (limit to top 5 entries)
#     text = ''
#     for entry in entries[:5]:
#         title = entry.get('title', 'Kein Titel')
#         summary = entry.get('summary', 'Keine Beschreibung')
#         text += f"Headline: {title}. Description: {summary}.\n\n"
    
#     return text.strip()


# def run_routine():
#     speak("Guten Morgen!")
#     desc_en, temp = get_weather("Zurich")
#     print(desc_en)
#     desc_de = WEATHER_TRANSLATIONS.get(desc_en.lower(), desc_en)
#     print(desc_de)
#     weather_text = f"Heute ist das Wetter {desc_de} bei {temp:.1f} Grad Celsius."
#     speak(weather_text)
#     speak("Möchtest Du noch etwas?")
#     command = listen_whisper()
#     print("I am listening")
#     print("Command:", command)
#     if "nachrichten" in command.lower():
#         speak("Hier sind die Nachrichten für heute:")  
#         text = get_news_from_rss()
#         print("Text:", text)
#         speak(text)
#     elif "musik" in command.lower():
#         speak("Okay, ich spiele deine Playlist.")
#         speak("Hier ist deine Playlist für heute:")
#         play_playlist()
#     elif "termine" in command.lower():
#         speak("Hier sind deine Termine für heute:")
#         events = get_icloud_events()
#         print("Events:", events)
#         speak(events)
#     else:
#         speak("Okay. Ich wünsche Dir einen schönen Tag!")


# if __name__ == "__main__":
#     run_routine()
