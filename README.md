# YouTube Playlist Video Renamer

A Python utility that:
- Fetches exact video titles from a YouTube playlist using the YouTube Data API
- Matches them against locally downloaded videos
- Renames local files using the correct playlist order and titles

## Features
- Uses official YouTube Data API v3
- Fuzzy title matching (robust against filename differences)
- Safe renaming with preview and confirmation
- Works in WSL / Linux environments

## Requirements
- Python 3.10+
- YouTube Data API key

## Setup
```bash
pip install google-api-python-client
```

## Usage

1. Configure API key and playlist ID
2. Set local video directory
3. Run:
    ```bash
    python rename_videos_by_title.py
    ```

## Notes

- Designed for learning and automation
- Can be extended into a CLI tool

