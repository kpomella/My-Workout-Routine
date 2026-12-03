#!/usr/bin/env python3
"""
Restore Resources from system media cache if needed.
Maps step media files back to original resource names.
"""

import os
import shutil

PROJECT_ROOT = "/storage/emulated/10/Antigravity/Workout"
RESOURCES_DIR = os.path.join(PROJECT_ROOT, "Resources")
MEDIA_DIR = "/storage/emulated/10/Antigravity/.gemini/antigravity/brain/8122ac60-cd7a-4021-af51-f0a9dbfd0043/.system_generated/logs/media"

mapping = {
    "step_8_media_0.jpg": "PXL_20261108_001254532.jpg",
    "step_9_media_0.jpg": "PXL_20261108_001352111.jpg",
    "step_10_media_0.jpg": "PXL_20261108_001357081.jpg",
    "step_11_media_0.jpg": "PXL_20261108_001517556.jpg",
    "step_12_media_0.jpg": "PXL_20261108_001525837.jpg",
    "step_14_media_0.jpg": "Screenshot_20261107-133907.png",
    "step_15_media_0.jpg": "Screenshot_20261107-133921.png",
    "step_16_media_0.jpg": "Screenshot_20261107-133942.png",
    "step_17_media_0.jpg": "Screenshot_20261107-133959.png",
    "step_19_media_0.jpg": "Screenshot_20261107-134005.png",
    "step_20_media_0.jpg": "Screenshot_20261107-134151.png",
    "step_21_media_0.jpg": "Screenshot_20261107-134201.png",
    "step_22_media_0.jpg": "Screenshot_20261107-134222.png",
    "step_24_media_0.jpg": "Screenshot_20261107-134238.png",
    "step_25_media_0.jpg": "Screenshot_20261107-134342.png",
    "step_26_media_0.jpg": "Screenshot_20261107-134353.png",
    "step_27_media_0.jpg": "Screenshot_20261107-134456.png",
    "step_29_media_0.jpg": "Screenshot_20261107-134514.png",
    "step_30_media_0.jpg": "Screenshot_20261107-134528.png",
    "step_31_media_0.jpg": "Screenshot_20261107-134549.png",
    "step_32_media_0.jpg": "Screenshot_20261107-134606.png",
    "step_33_media_0.jpg": "Screenshot_20261107-134615.png",
}

def restore():
    os.makedirs(RESOURCES_DIR, exist_ok=True)
    restored_count = 0
    for src_name, target_name in mapping.items():
        src_path = os.path.join(MEDIA_DIR, src_name)
        target_path = os.path.join(RESOURCES_DIR, target_name)
        if os.path.exists(src_path):
            shutil.copy2(src_path, target_path)
            restored_count += 1
    print(f"Restored {restored_count} files into {RESOURCES_DIR}")

if __name__ == "__main__":
    restore()
