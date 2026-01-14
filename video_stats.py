
import requests
import json

import os
from dotenv import load_dotenv


load_dotenv (dotenv_path="./.env")

API_KEY = os.getenv("API_KEY")

print (API_KEY)

Channel_Handle = "MrBeast"

def get_playlist_id ():

    try: 
        
    # Fixed: removed the ']' bracket and changed ContentDetails to contentDetails
        url = f"https://youtube.googleapis.com/youtube/v3/channels?part=contentDetails&forHandle={Channel_Handle}&key={API_KEY}"

        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        print(json.dumps(data, indent=4))
        Channel_Items = data['items'][0]
        Channel_Playlist_id = Channel_Items['contentDetails']['relatedPlaylists']['uploads']
        print (Channel_Playlist_id)
        return Channel_Playlist_id
    
    except requests.exceptions.RequestException as e:
        raise e


if __name__ == "__main__":
    print ("get_playlist_id will be executed")
    get_playlist_id()
else:
    print ("get_playlist_id won't be executed")