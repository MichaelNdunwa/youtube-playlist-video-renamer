from googleapiclient.discovery import build

# ===========================================
# CONFIGURATION
# ===========================================
API_KEY = "XXXXXXXXXXXXXXXXXXXXXXXXXXXXX"  # Replace with your actual API key
# YOUTUBE_PLAYLIST_URL = "https://youtube.com/playlist?list=PLZPZq0r_RZOOkUQbat8LyQii36cJf2SWT&si=ZvKcrVCzW1txs3u6"
PLAYLIST_ID = "PLZPZq0r_RZOOkUQbat8LyQii36cJf2SWT" # Playlist ID extracted from the URL, replace as needed


# ===========================================
# YOUTUBE CLIENT
# ===========================================
youtube = build("youtube", "v3", developerKey=API_KEY)


def get_playlist_video_names(playlist_id):
    video_name = []
    next_page_token = None
    index = 1

    while True:
        pl_request = youtube.playlistItems().list(
            part="snippet",
            playlistId=playlist_id,
            maxResults=50,
            pageToken=next_page_token
        )

        response = pl_request.execute()

        for item in response["items"]:
            video_title = item["snippet"]["title"]
            video_name.append(f"{index}. {video_title}")
            index += 1
            
        next_page_token = response.get("nextPageToken")

        if not next_page_token:
            break
    
    return video_name

if __name__ == "__main__":
    video_names = get_playlist_video_names(PLAYLIST_ID)
    
    for name in video_names:
        print(name)