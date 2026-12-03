#!/usr/bin/env python3
"""
find_videos.py
Searches YouTube for each exercise and verifies a real, working YouTube video ID and title.
"""
import json
import re
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

EXERCISES = {
    "chin_tucks": "supine chin tucks physical therapy exercise tutorial",
    "pelvic_tilt_bridge": "pelvic tilt to glute bridge physical therapy",
    "towel_calf_stretch": "seated towel calf stretch plantar fasciitis",
    "doorway_pec_stretch": "doorway pec stretch physical therapy",
    "frozen_bottle_roll": "frozen water bottle roll plantar fasciitis",
    "prone_cobra": "prone cobra exercise physical therapy",
    "deadbug": "dead bug exercise physical therapy core",
    "big_toe_stretch": "plantar fascia stretch pulling toes back",
    "supine_hamstring_stretch": "supine hamstring towel stretch physical therapy",
    "quad_sets": "isometric quad sets with towel roll",
    "straight_leg_raise": "straight leg raise physical therapy knee",
    "double_knee_to_chest": "double knee to chest stretch low back",
    "bird_dog": "bird dog exercise physical therapy",
    "posterior_shoulder_stretch": "cross body shoulder stretch physical therapy",
    "levator_scapulae_stretch": "levator scapulae stretch physical therapy",
    "lat_doorframe_stretch": "lat stretch doorway",
    "clamshells": "side lying clamshell exercise physical therapy",
    "ankle_alphabet": "ankle alphabet exercise physical therapy",
    "no_moneys": "band no money exercise rotator cuff",
    "cable_er": "cable external rotation shoulder",
    "wall_slides": "scapular wall slides exercise",
    "side_lying_er": "side lying dumbbell external rotation",
    "cat_camel": "cat camel exercise Stuart McGill",
    "band_pull_apart": "band pull apart exercise form",
    "hip_90_90": "90 90 hip mobility transitions",
    "banded_tke": "terminal knee extension band exercise",
    "supported_90_90_er": "90 90 external rotation dumbbell shoulder",
    "cuban_press": "dumbbell cuban press form",
    "prone_ytw": "prone Y T W shoulder exercise",
    "frontal_db_er": "dumbbell external rotation at 90 degrees abduction",
    "face_pulls": "cable face pull with external rotation",
    "thoracic_foam_roller": "thoracic extension foam roller exercise",
    "banded_ankle_mob": "banded ankle dorsiflexion mobilization",
    "wall_calf_stretch": "standing gastroc and soleus calf stretch wall",
    "incline_db_press": "incline dumbbell press neutral grip form",
    "seated_neutral_db_press": "seated neutral grip dumbbell shoulder press",
    "cable_crossover": "standing cable chest fly form",
    "rope_pushdown": "tricep rope pushdown form",
    "flat_neutral_db_press": "neutral grip dumbbell bench press",
    "landmine_press": "half kneeling landmine shoulder press",
    "low_to_high_cable_fly": "low to high cable chest fly",
    "overhead_rope_ext": "overhead cable tricep rope extension",
    "seated_cable_row": "seated cable row neutral grip form",
    "lat_pulldown": "wide grip lat pulldown form",
    "db_rdl": "dumbbell romanian deadlift form",
    "incline_hammer_curl": "incline dumbbell hammer curl",
    "chest_supported_db_row": "chest supported incline dumbbell row",
    "half_kneeling_pulldown": "half kneeling single arm lat pulldown",
    "kickstand_rdl": "b stance kickstand dumbbell rdl",
    "incline_db_curl": "incline dumbbell bicep curl",
    "goblet_squat_box": "dumbbell goblet squat to bench box",
    "single_leg_rdl": "single leg kettlebell rdl form",
    "leg_press_high": "leg press foot placement knees",
    "eccentric_heel_drop": "eccentric heel drop stairs achilles plantar",
    "db_box_squat": "dumbbell box squat form",
    "suitcase_carry": "dumbbell suitcase carry exercise",
    "seated_leg_curl": "seated leg curl machine form",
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
            # Find first videoId in ytInitialData
            matches = re.findall(r'"videoId":"([a-zA-Z0-9_-]{11})"', html)
            for vid in matches:
                # Verify via oembed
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
    results = {}
    with ThreadPoolExecutor(max_workers=10) as ex:
        for key, res in ex.map(search_youtube, EXERCISES.items()):
            results[key] = res
            print(f"{key}: {res.get('url')} - {res.get('title')} ({res.get('author')})")
    
    out_file = "/storage/emulated/10/Antigravity/Workout/Scripts/verified_videos.json"
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    print(f"\nSaved {len(results)} verified videos to {out_file}")

if __name__ == "__main__":
    main()
