# Voice Assistant

A Python-based voice assistant that provides weather updates, news, calendar events, and Spotify music playback, all controlled via voice commands in German.

---

## Features

- Weather information with German translations
- Latest news headlines from RSS feeds
- Integration with iCloud Calendar to list events
- Spotify playlist playback control
- Voice recognition using Whisper and microphone input
- Text-to-speech output in German

---

## Setup

### Requirements

- Python 3.8+
- `ffmpeg` installed on your system (required by `gTTS` and `playsound`)
- A Spotify account with a playlist URI
- An iCloud account with app-specific password enabled

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/yourusername/voice-assistant.git
   cd voice-assistant

2. Create and activate a virtual environment:

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate

3. Install dependencies:

    ```bash
    pip install -r requirements.txt

4. Create a .env file in the project root and add your API keys and credentials:

     ```bash
    OPEN_WEATHER_MAP_API_KEY=your_openweather_api_key
    SPOTIPY_CLIENT_ID=your_spotify_client_id
    SPOTIPY_CLIENT_SECRET=your_spotify_client_secret
    SPOTIPY_REDIRECT_URI=http://localhost:8888/callback
    PLAYLIST_URI=spotify:playlist:your_playlist_uri
    APPLE_ID=your_icloud_email
    APP_PASSWORD=your_app_specific_password

5. Run the assistant:

    ```bash
    python main.py

## Acknowledgments

Uses Whisper for speech recognition
Weather data from OpenWeatherMap
News from 20min RSS feed
Spotify API for music playback
