#!/usr/bin/env python3
"""
build_workout_markdown.py
Generates Output/workout_routine.md directly from the master schedule data in build_schedule_site.py
so the Markdown reference and the interactive HTML schedule are always 100% synchronized.
"""

from pathlib import Path
from build_schedule_site import load_videos, build_schedule_data

OUTPUT_MD = Path("/storage/emulated/10/Antigravity/Workout/Output/workout_routine.md")

def generate_markdown():
    videos = load_videos()
    schedule = build_schedule_data(videos)

    lines = [
        "# Clinical Physical Therapy & Longevity Strength Schedule",
        "",
        "**Target Profile:** Mature adult trainee managing cervical/lumbar spine care, rotator cuff health, patellofemoral knee stability, and plantar fascia rehabilitation.",
        "**Weekly Structure:** 3 Commercial Gym Strength & Longevity Days (`Mon` Push, `Wed` Pull, `Fri` Legs — ~60 mins) + 4 Home PT & Active Mobility Days (`Tue`, `Thu`, `Sat`, `Sun`).",
        "**Periodization:** 2-Week Alternating Rotation (**Week A: Sagittal Plane Focus** vs. **Week B: Frontal 90° Focus**) anchored by non-negotiable **BayLife** & **Foot and Ankle Specialists** clinical protocols.",
        "",
        "---",
        "",
        "## Core Longevity & Structural Balance Principles",
        "",
        "1. **Zero-Impact Synovial Pulse Raiser:** Every gym session begins with 3–4 minutes of easy spinning on a stationary bike to warm up synovial fluid in the knees and hips without plantar fascia impact.",
        "2. **3D Shoulder & Pull-to-Push Balance:** Pressing is balanced with **Scapular-Plane Lateral Raises (Scaption, 30° forward angle)** on Push Day and dedicated **Rear Delt / Upper-Back Flyes** on Pull Day so pulling volume equals or exceeds pushing volume.",
        "3. **Complete Lower-Body Triad (Squat + Hinge + Curl + Carry):** Every Leg Day pairs a vertical-shin **Box/Goblet Squat** with a **Hip Hinge (RDL)** and a **Seated Leg Curl** (strengthening the hamstrings at both the hip and the knee joint to stabilize the meniscus), finished with **Loaded Carries** (*Farmer's* or *Suitcase Carry*) and **Controlled Stair Eccentric Heel Drops**.",
        "4. **Thoracic Rotation & Anti-Rotation Core:** Upper-back rotational mobility (*Open Books* & *Thread-the-Needle*) spares the neck and lower back from twisting torque, while **Cable Pallof Presses** train the lumbar core to resist rotational shear.",
        "5. **Strict Foot & Ankle Contraindications:**",
        "   - ❌ **NO** bilateral standing heel/calf raises.",
        "   - ❌ **NO** unassisted flat-ground single-leg balancing.",
        "   - ✅ **YES** to seated towel calf stretches, big-toe plantar stretches, handrail-assisted stair eccentric heel drops, and post-session frozen water bottle rolls.",
        "",
        "---",
        "",
    ]

    for week_key in ["weekA", "weekB"]:
        week = schedule[week_key]
        lines.append(f"## {week['label']}")
        lines.append(f"*{week['description']}*")
        lines.append("")

        for day in week["days"]:
            lines.append(f"### {day['dayName']} ({day['dayShort']}): {day['title']}")
            lines.append(f"- **Location:** {day['location']} | **Duration:** {day['duration']}")
            lines.append(f"- **Focus:** {day['summary']}")
            lines.append("")

            for phase in day["phases"]:
                lines.append(f"#### {phase['phaseTitle']}")
                lines.append(f"*{phase['phaseSubtitle']}*")
                lines.append("")
                lines.append("| # | Exercise | Target Area | Sets | Reps / Hold | Tempo | Rest | Clinical & Form Cues | Video Demo |")
                lines.append("|:---:|:---|:---|:---:|:---:|:---:|:---:|:---|:---|")

                for idx, ex in enumerate(phase["exercises"], start=1):
                    cues = ex["cues"]
                    if ex["safety"]:
                        cues += f" *(🛡️ {ex['safety']})*"
                    vid_link = f"[Watch Video]({ex['videoUrl']})"
                    lines.append(
                        f"| {idx} | **{ex['name']}** | {ex['target']} | {ex['sets']} | {ex['reps']} | `{ex['tempo']}` | {ex['rest']} | {cues} | {vid_link} |"
                    )
                lines.append("")

            lines.append("---")
            lines.append("")

    md_text = "\n".join(lines)
    OUTPUT_MD.write_text(md_text, encoding="utf-8")
    print(f"Successfully synchronized {OUTPUT_MD} ({len(md_text)} bytes)")

if __name__ == "__main__":
    generate_markdown()
