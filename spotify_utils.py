import os
import spotipy
from spotipy.oauth2 import SpotifyOAuth

def get_spotify_client():
    sp_oauth = SpotifyOAuth(
        client_id=os.environ.get('SPOTIPY_CLIENT_ID'),
        client_secret=os.environ.get('SPOTIPY_CLIENT_SECRET'),
        redirect_uri=os.environ.get('SPOTIPY_REDIRECT_URI'),
        scope='user-library-read playlist-modify-private user-read-playback-state user-modify-playback-state'
    )

    token_info = sp_oauth.get_cached_token()
    if not token_info or sp_oauth.is_token_expired(token_info):
        auth_url = sp_oauth.get_authorize_url()
        print("Please navigate here and authorize:", auth_url)
        response = input("Enter the full URL you were redirected to: ").strip()
        code = sp_oauth.parse_response_code(response)
        token_info = sp_oauth.get_access_token(code, as_dict=True)

    access_token = token_info["access_token"]
    sp = spotipy.Spotify(auth=access_token)
    return sp

def play_playlist():
    sp = get_spotify_client()

    devices = sp.devices().get('devices', [])
    if not devices:
        print("No active Spotify devices found.")
        return
    device_id = devices[0]['id']

    playlist_uri = os.environ.get('PLAYLIST_URI')
    if not playlist_uri:
        print("No PLAYLIST_URI set in environment.")
        return

    playlist = sp.playlist(playlist_uri)
    print(f"Playing playlist: {playlist['name']} - {playlist['description']}")

    sp.shuffle(state=True, device_id=device_id)
    sp.start_playback(device_id=device_id, context_uri=playlist_uri)
