#!/usr/bin/env python3
"""
add_new_videos.py
Fetches and verifies YouTube videos for the new longevity and balance exercises,
merging them into Scripts/verified_videos.json.
"""
import json
import re
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

VIDEOS_PATH = "/storage/emulated/10/Antigravity/Workout/Scripts/verified_videos.json"

NEW_EXERCISES = {
    "stationary_bike": "stationary bike warm up knee physical therapy",
    "scaption_lateral_raise": "scapular plane lateral raise dumbbell scaption",
    "reverse_pec_deck": "reverse pec deck rear delt fly form",
    "incline_rear_delt_fly": "chest supported incline dumbbell rear delt fly",
    "thoracic_open_book": "side lying open book thoracic rotation physical therapy",
    "thread_the_needle": "thread the needle thoracic mobility exercise",
    "pallof_press": "cable pallof press exercise tutorial",
    "farmers_carry": "dumbbell farmers walk carry form",
}

def search_youtube(key_query):
    key, query = key_query
    url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(query)
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
            "Accept-Language": "en-US,en;q=0.9",
        }
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            html = resp.read().decode("utf-8", errors="ignore")
            matches = re.findall(r'"videoId":"([a-zA-Z0-9_-]{11})"', html)
            for vid in matches:
                oembed_url = f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={vid}&format=json"
                with urllib.request.urlopen(oembed_url, timeout=5) as oresp:
                    data = json.loads(oresp.read().decode("utf-8"))
                    return key, {
                        "videoId": vid,
                        "url": f"https://www.youtube.com/watch?v={vid}",
                        "title": data.get("title", ""),
                        "author": data.get("author_name", "")
                    }
    except Exception as e:
        return key, {"error": str(e)}
    return key, {"error": "not found"}

def main():
    with open(VIDEOS_PATH, "r", encoding="utf-8") as f:
        videos = json.load(f)

    with ThreadPoolExecutor(max_workers=8) as ex:
        for key, res in ex.map(search_youtube, NEW_EXERCISES.items()):
            videos[key] = res
            print(f"{key}: {res.get('url')} - {res.get('title')} ({res.get('author')})")

    with open(VIDEOS_PATH, "w", encoding="utf-8") as f:
        json.dump(videos, f, indent=2)
    print(f"\nTotal verified videos in {VIDEOS_PATH}: {len(videos)}")

if __name__ == "__main__":
    main()
