# 🏋️‍♂️ Clinical PT & Longevity Strength Schedule (`My-Workout-Routine`)

A personalized, periodized **3-Day Commercial Gym Strength (Push / Pull / Legs)** and **Daily Clinical Physical Therapy** web application hosted on **Firebase Hosting** and secured with **Firebase Authentication**.

🌐 **Live Web App:** [https://my-workout-routine-5c07f.web.app](https://my-workout-routine-5c07f.web.app)

---

## ✨ Features

* **🔒 Private Firebase Authentication Gate:**
  * Protected by Firebase Email/Password Authentication (`disabledUserSignup: true` so public registration is disabled).
  * Persistent browser login session for convenience at the gym, plus built-in **Change Password** and **Password Reset Email** workflows.
* **📅 Interactive 7-Day Weekly Schedule (`Mon` – `Sun`):**
  * **Monday:** Push Day (Chest, 3D Shoulders & Triceps + PT)
  * **Tuesday:** Home PT & Active Recovery (Morning Plantar + Evening Spine/Knee Reset)
  * **Wednesday:** Pull Day (Upper Back, Lats, Rear Delts, Biceps & Anti-Rotation Core + PT)
  * **Thursday:** Home PT & Active Recovery
  * **Friday:** Leg Day (Knee-Spared Squat + Hip Hinge + Knee-Flexion Curl + Loaded Carry + Ankle/Achilles Rehab)
  * **Saturday:** Active Mobility & Tendon Rehab Flow
  * **Sunday:** Rest & Decompression Day
* **🔄 2-Week Alternating Periodization (`Week A` vs. `Week B`):**
  * **Clinical PT (Fixed Anchor):** Protocols from **BayLife Physical Therapy** (neck/cervical, lumbar, knee/VMO) and **Foot & Ankle Specialists** (plantar fascia & Achilles rehab) remain consistent every week.
  * **Week A (Sagittal Plane Focus):** Arm-at-side rotator cuff external rotations (*Band No Money's, Sagittal Cable ER, Side-Lying DB ER*), Thoracic *Open Books*, 30° Neutral Incline DB Press, Goblet Box Squats, DB RDLs, Seated Leg Curls, and Farmer's Carries.
  * **Week B (Frontal 90° Plane Focus):** Elevated 90° rotator cuff conditioning (*Supported 90/90 Shoulder Horn DB ER, Frontal DB ER, Cuban Press*), Quadruped *Thread-the-Needle*, Half-Kneeling Landmine Press, Chest-Supported Incline Rows, Dumbbell Box Squats, Kickstand B-Stance RDLs, and Suitcase Carries.
* **📺 65 Verified Instructional Exercise Videos:**
  * Every exercise includes both an inline **▶ Watch Video Demo** player and an **↗ Open on YouTube** link verified via YouTube's oEmbed API.
* **✅ Gym Progress Tracking:**
  * Check off exercises as you complete them—progress bars update automatically per day and persist in `localStorage`.

---

## 📁 Repository Structure

```text
.
├── Output/
│   ├── index.html             # Compiled standalone Firebase-Auth web application
│   └── workout_routine.md     # Complete synchronized Markdown reference guide
├── Scripts/
│   ├── build_schedule_site.py # Master schedule data & HTML application generator
│   ├── build_workout_markdown.py # Synchronizes Output/workout_routine.md from master data
│   ├── find_videos.py         # YouTube search & oEmbed verification script
│   ├── add_new_videos.py      # Incremental video verifier for longevity upgrades
│   ├── verified_videos.json   # Database of 65 verified YouTube exercise demos
│   └── deploy.sh              # One-command build & Firebase Hosting deployment script
├── Resources/                 # Source clinical PT handouts & past training routines
├── firebase.json              # Firebase Hosting configuration
├── .firebaserc                # Firebase project alias (my-workout-routine-5c07f)
└── README.md                  # Project documentation
```

---

## 🚀 Building & Deploying Updates

To rebuild the HTML app and Markdown reference from [`Scripts/build_schedule_site.py`](Scripts/build_schedule_site.py) and deploy live to Firebase Hosting:

```bash
python3 Scripts/build_schedule_site.py
python3 Scripts/build_workout_markdown.py
./Scripts/deploy.sh
```
