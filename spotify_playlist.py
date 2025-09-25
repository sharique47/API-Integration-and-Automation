"""
Billboard to Spotify Playlist Creator
Creates Spotify playlists based on historical Billboard Hot 100 charts.
"""

from bs4 import BeautifulSoup
import requests
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Spotify API Configuration
CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID")
CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")
REDIRECT_URI = os.getenv("SPOTIFY_REDIRECT_URI", "http://127.0.0.1:8888/callback/")
SPOTIFY_USERNAME = os.getenv("SPOTIFY_USERNAME")

def get_user_input():
    """Get date input from user"""
    date = input("Which year do you want to travel to? Type the date in this format YYYY-MM-DD: ")
    return date

def scrape_billboard_chart(date):
    """Scrape Billboard Hot 100 chart for given date"""
    billboard_url = f"https://www.billboard.com/charts/hot-100/{date}"
    
    header = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 "
                      "Safari/537.36"
    }
    
    try:
        response = requests.get(billboard_url, headers=header)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, "html.parser")
        song_name_span = soup.select("li ul li h3")
        song_names = [songs.getText().strip() for songs in song_name_span]
        
        print(f"Found {len(song_names)} songs from Billboard Hot 100 for {date}")
        return song_names
    
    except requests.RequestException as e:
        print(f"Error scraping Billboard chart: {e}")
        return []

def setup_spotify_client():
    """Initialize Spotify client with OAuth"""
    try:
        sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
            client_id=CLIENT_ID,
            client_secret=CLIENT_SECRET,
            redirect_uri=REDIRECT_URI,
            scope="playlist-modify-private",
            cache_path="token.txt",
            username=SPOTIFY_USERNAME,
            show_dialog=True
        ))
        return sp
    except Exception as e:
        print(f"Error setting up Spotify client: {e}")
        return None

def search_songs_on_spotify(sp, song_names, year):
    """Search for songs on Spotify and collect URIs"""
    song_uris = []
    not_found_songs = []
    
    for song in song_names:
        try:
            # Search with both track name and year for better accuracy
            result = sp.search(q=f"track:{song} year:{year}", type="track")
            
            if result["tracks"]["items"]:
                uri = result["tracks"]["items"][0]["uri"]
                song_uris.append(uri)
                print(f"Found: {song}")
            else:
                not_found_songs.append(song)
                print(f"Not found: {song}")
                
        except Exception as e:
            print(f"Error searching for {song}: {e}")
            not_found_songs.append(song)
    
    print(f"\nSuccessfully found {len(song_uris)} out of {len(song_names)} songs")
    if not_found_songs:
        print(f"Songs not found on Spotify: {len(not_found_songs)}")
    
    return song_uris

def create_spotify_playlist(sp, date, song_uris):
    """Create Spotify playlist and add songs"""
    try:
        user_id = sp.current_user()["id"]
        print(f"Creating playlist for user: {user_id}")
        
        # Create playlist
        playlist = sp.user_playlist_create(
            user=user_id, 
            name=f"{date} Billboard Hot 100", 
            public=False,
            description=f"Billboard Hot 100 chart from {date} - Created automatically"
        )
        
        # Add songs to playlist
        if song_uris:
            sp.playlist_add_items(playlist_id=playlist["id"], items=song_uris)
            print(f"Playlist created successfully: {playlist['name']}")
            print(f"Added {len(song_uris)} songs to the playlist")
            print(f"Playlist URL: {playlist['external_urls']['spotify']}")
        else:
            print("No songs were found to add to the playlist")
        
        return playlist
    
    except Exception as e:
        print(f"Error creating playlist: {e}")
        return None

def main():
    """Main function to orchestrate the playlist creation process"""
    print("Billboard to Spotify Playlist Creator")
    print("=" * 40)
    
    # Validate environment variables
    required_vars = [CLIENT_ID, CLIENT_SECRET]
    if not all(required_vars):
        print("Error: Missing Spotify API credentials. Please check your .env file.")
        return
    
    # Get user input
    date = get_user_input()
    year = date.split("-")[0]
    
    # Scrape Billboard chart
    print(f"\nScraping Billboard Hot 100 for {date}...")
    song_names = scrape_billboard_chart(date)
    
    if not song_names:
        print("No songs found. Please check the date format and try again.")
        return
    
    # Setup Spotify client
    print("Setting up Spotify connection...")
    sp = setup_spotify_client()
    if not sp:
        print("Failed to connect to Spotify. Please check your credentials.")
        return
    
    # Search for songs on Spotify
    print(f"\nSearching for songs on Spotify...")
    song_uris = search_songs_on_spotify(sp, song_names, year)
    
    # Create playlist
    print(f"\nCreating Spotify playlist...")
    playlist = create_spotify_playlist(sp, date, song_uris)
    
    if playlist:
        print(f"\nSuccess! Your playlist '{date} Billboard Hot 100' has been created!")
    else:
        print("Failed to create playlist. Please try again.")

if __name__ == "__main__":
    main()
