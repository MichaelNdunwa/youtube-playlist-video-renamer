import os
import re
from difflib import SequenceMatcher
from get_playlist_video_names import get_playlist_video_names

# ===========================================
# CONFIGURATION
# ===========================================
# YOUTUBE_PLAYLIST_URL = "https://youtube.com/playlist?list=PLZPZq0r_RZOOkUQbat8LyQii36cJf2SWT&si=ZvKcrVCzW1txs3u6"
PLAYLIST_ID = "PLZPZq0r_RZOOkUQbat8LyQii36cJf2SWT" # Playlist ID extracted from the URL, replace as needed
LOCAL_VIDEO_DIR = "/mnt/c/Users/x/Videos/python videos" # Directory containing local video files

VIDEO_EXTENSIONS = {".mp4", ".mkv", ".avi", ".mov"}
SIMILARITY_THRESHOLD = 0.9 # Adjust this threshold as needed for matching sensitivity (0 to 1)

def sanitize_filename(name):
    """Remove characters invalid in Windows filenames"""
    return re.sub(r'[<>:"/\\|?"]', "", name)

def normalize(text):
    """
    Normalize text for matching:
    - lowercase
    - remove punctuation
    - remove resolutions
    """
    text = text.lower()
    text = re.sub(r"\(.*?p\)", "", text)
    text = re.sub(r"[^a-z0-9\s]", "", text)
    return text.strip()

def similarity(a, b):
    return SequenceMatcher(None, a, b).ratio()

def get_local_vidoes(directory):
    return [
        f for f in os.listdir(directory)
        if os.path.splitext(f)[1].lower() in VIDEO_EXTENSIONS
    ]

def rename_videos():
    playlist_titles = get_playlist_video_names(PLAYLIST_ID)
    local_files = get_local_vidoes(LOCAL_VIDEO_DIR)

    unmatched_files = set(local_files)
    matched = {}

    for playlist_title in playlist_titles:
        normalized_playlist = normalize(playlist_title.split(". ", 1)[1])

        best_match = None
        best_score = 0
        
        for local_file in unmatched_files:
            normalized_local = normalize(local_file)

            score = similarity(normalized_playlist, normalized_local)

            if score > best_score:
                best_match = local_file
                best_score = score

        if best_match and best_score >= SIMILARITY_THRESHOLD:
            matched[best_match] = playlist_title
            unmatched_files.remove(best_match)
        else:
            print(f"⚠️ No good match for: {playlist_title}")
    
    print("\n--- PREVIEW ---\n")
    for old, new in matched.items():
        print(f"{old} ==> {new}")
    
    confirm = input("\nProceed with renaming? (y/n): ").strip().lower()
    if confirm != "y":
        print("❌ Aborted.")
        return

    for old, new_title in matched.items():
        ext = os.path.splitext(old)[1]
        safe_name = sanitize_filename(new_title) + ext

        os.rename(
            os.path.join(LOCAL_VIDEO_DIR, old),
            os.path.join(LOCAL_VIDEO_DIR, safe_name)
        )

    print("\n✅ Renaming completed successfully.")

if __name__ == "__main__":
    rename_videos()