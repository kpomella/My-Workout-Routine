#!/usr/bin/env python3
"""
build_schedule_site.py
Generates a clean, colorful, interactive Weekly Workout Schedule website in Output/index.html
protected by Firebase Authentication (Email/Password), with verified YouTube video links,
embedded video previews, and balanced strength/longevity programming.
"""

import json
from pathlib import Path

VIDEOS_PATH = Path("/storage/emulated/10/Antigravity/Workout/Scripts/verified_videos.json")
OUTPUT_HTML = Path("/storage/emulated/10/Antigravity/Workout/Output/index.html")

def load_videos():
    with open(VIDEOS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def ex(vid_map, key, name, target, sets, reps, tempo, rest, cues, safety=None):
    v = vid_map.get(key, {})
    return {
        "id": key,
        "name": name,
        "target": target,
        "sets": sets,
        "reps": reps,
        "tempo": tempo,
        "rest": rest,
        "cues": cues,
        "safety": safety or "",
        "videoId": v.get("videoId", ""),
        "videoUrl": v.get("url", f"https://www.youtube.com/results?search_query={name.replace(' ', '+')}"),
        "videoTitle": v.get("title", f"{name} Demo"),
        "videoAuthor": v.get("author", "YouTube"),
    }

def build_schedule_data(v):
    # Shared Home PT Routine for Tue / Thu
    home_pt_phases = [
        {
            "phaseTitle": "Morning Protocol: First Steps Out of Bed",
            "phaseSubtitle": "Complete before stepping barefoot onto hard floors (8 mins)",
            "theme": "pt",
            "exercises": [
                ex(v, "big_toe_stretch", "Plantar Fascia Big-Toe Stretch", "Plantar Fascia / Great Toe", "3 sets", "30s hold / foot", "Static", "15s",
                   "Cross foot over opposite knee. Grab the base of your big toe and gently pull it backward toward your shin until you feel firm tension in the arch.",
                   "Foot & Ankle Specialists anchor exercise."),
                ex(v, "towel_calf_stretch", "Seated Towel Calf & Arch Stretch", "Gastrocnemius / Plantar Arch", "2 sets", "30s hold / leg", "Static", "15s",
                   "Sit with leg extended straight. Loop a towel around the ball of your foot and pull gently toward your chest without bending the knee."),
                ex(v, "ankle_alphabet", "Seated Ankle Alphabet", "Ankle Mobility & Synovial Flow", "2 sets", "A to Z / foot", "Smooth", "15s",
                   "While seated with foot suspended, use your big toe to trace capital letters A through Z in the air. Warms up the joint with zero weight-bearing stress."),
            ]
        },
        {
            "phaseTitle": "Evening Protocol: Spine, Neck & Knee Reset",
            "phaseSubtitle": "Decompress the neck, lower back, and knees (10 mins)",
            "theme": "cooldown",
            "exercises": [
                ex(v, "chin_tucks", "Supine Cervical Chin Tucks", "Deep Neck Flexors", "2 sets", "10 reps (5s hold)", "1-5-1-0", "30s",
                   "Lie flat on your back. Gently nod your chin inward and press the back of your head into the mat/pillow (making a double chin) without lifting your head."),
                ex(v, "pelvic_tilt_bridge", "Pelvic Tilts to Glute Bridge", "Lumbar Spine & Glutes", "2 sets", "12 reps (3s hold)", "2-3-1-1", "30s",
                   "Flatten your lower back against the mat by tilting your pelvis upward, then drive through your heels to lift hips into a bridge. Squeeze glutes for 3 seconds."),
                ex(v, "deadbug", "Deadbug Core Bracing", "Deep Abdominal Core", "2 sets", "8 reps / side", "3-1-2-1", "30s",
                   "Lie on your back with arms and knees raised at 90°. Crush your lower back into the floor and slowly lower opposite arm and leg without letting your back arch."),
                ex(v, "quad_sets", "Isometric Quad Sets with Towel Roll", "VMO / Patellar Stability", "2 sets", "10 reps (5s hold)", "1-5-1-0", "20s",
                   "Sit with leg straight and a small rolled towel under your knee. Press the back of your knee down into the towel by tightening the top of your thigh."),
                ex(v, "frozen_bottle_roll", "Frozen Water Bottle Plantar Roll", "Plantar Fascia Cryotherapy", "1 set", "4-5 mins / foot", "Slow roll", "None",
                   "Roll the arch of your foot back and forth over a frozen water bottle from heel to ball of foot. Combines myofascial release with cold therapy."),
            ]
        }
    ]

    weekend_sat_phases = [
        {
            "phaseTitle": "Morning Foot & Ankle Rehab",
            "phaseSubtitle": "Tendon remodeling & arch mobility (8 mins)",
            "theme": "pt",
            "exercises": [
                ex(v, "big_toe_stretch", "Plantar Fascia Big-Toe Stretch", "Plantar Fascia", "3 sets", "30s hold / foot", "Static", "15s",
                   "Pull big toe gently back toward shin while seated to pre-tension and mobilize the plantar aponeurosis."),
                ex(v, "towel_calf_stretch", "Seated Towel Calf Stretch", "Gastrocnemius / Soleus", "2 sets", "30s hold / leg", "Static", "15s",
                   "Keep knee straight and gently pull forefoot back with a towel."),
                ex(v, "eccentric_heel_drop", "Controlled Stair Eccentric Heel Drops", "Achilles & Plantar Complex", "3 sets", "10 reps / foot", "4-1-1-0", "60s",
                   "Hold handrail on bottom stair step. Press up with BOTH feet, shift weight onto ONE foot, and lower your heel slowly over 4 seconds below step level.",
                   "Replaces standard standing calf raises (which are contraindicated on your PT sheet)."),
            ]
        },
        {
            "phaseTitle": "Full-Body Longevity & Thoracic/Hip Mobility Flow",
            "phaseSubtitle": "Thoracic rotation, hip capsule, and scapular maintenance (14 mins)",
            "theme": "mobility",
            "exercises": [
                ex(v, "thoracic_open_book", "Side-Lying Thoracic 'Open Books'", "Thoracic Rotation / Posture", "2 sets", "8 reps / side", "3-2-3-0", "30s",
                   "Lie on your side with top knee resting on a foam roller/pillow at 90°. Rotate your top arm across your body toward the floor behind you, following your hand with your eyes."),
                ex(v, "cat_camel", "Cat-Camel Spinal Mobilization", "Thoracolumbar Spine", "2 sets", "8 slow cycles", "3-2-3-0", "30s",
                   "On hands and knees, gently alternate between rounding your mid-back upward and softly extending. Move within a comfortable, pain-free arc."),
                ex(v, "hip_90_90", "90/90 Seated Hip Rotational Flow", "Hip Internal & External Rotation", "2 sets", "8 reps / side", "3-2-3-0", "30s",
                   "Sit on the floor with both knees bent at 90°. Keep chest tall and smoothly rotate knees from side to side to lubricate the hip capsules."),
                ex(v, "thoracic_foam_roller", "Thoracic Extension over Foam Roller", "Upper Back / Posture", "2 sets", "8 passes", "2-2-2-0", "30s",
                   "Place foam roller across mid-back (shoulder blades). Support head with hands and gently extend upper back over the roller without arching lower back."),
                ex(v, "supine_hamstring_stretch", "Supine Hamstring Towel Stretch", "Posterior Chain / Low Back", "2 sets", "30s hold / leg", "Static", "15s",
                   "Lie on back, loop towel behind midfoot, and straighten knee until a mild stretch is felt in the back of the thigh."),
            ]
        }
    ]

    weekend_sun_phases = [
        {
            "phaseTitle": "Sunday Rest & Recovery Protocol",
            "phaseSubtitle": "Light decompression & tissue recovery (10 mins)",
            "theme": "pt",
            "exercises": [
                ex(v, "big_toe_stretch", "Morning Big-Toe Plantar Stretch", "Plantar Fascia", "3 sets", "30s hold / foot", "Static", "15s",
                   "Perform seated on edge of bed before taking your first steps of the day."),
                ex(v, "double_knee_to_chest", "Double Knee-to-Chest Stretch", "Lumbar Facet Decompression", "2 sets", "30s hold", "Static", "20s",
                   "Lie flat on your back and gently hug both knees toward your chest, breathing deeply into your lower back."),
                ex(v, "levator_scapulae_stretch", "Seated Levator Scapulae & Neck Stretch", "Cervical Spine / Upper Trap", "2 sets", "30s hold / side", "Static", "15s",
                   "Sit tall, turn nose 45° toward your armpit, and gently tilt head downward until a mild stretch is felt along the back/side of the neck."),
                ex(v, "frozen_bottle_roll", "Frozen Water Bottle Plantar Roll", "Plantar Fascia", "1 set", "5 mins / foot", "Slow roll", "None",
                   "Relaxing evening ice roll across the arch of each foot."),
            ]
        }
    ]

    return {
        "weekA": {
            "label": "Week A — Sagittal Plane Focus",
            "description": "Arm-at-side rotator cuff conditioning + balanced 3D shoulder, back, and lower-body longevity lifts",
            "days": [
                {
                    "dayShort": "MON",
                    "dayName": "Monday",
                    "title": "Push Day (Chest, 3D Shoulders & Triceps)",
                    "location": "Commercial Gym",
                    "duration": "60 Mins",
                    "type": "gym",
                    "accent": "#2563eb",
                    "summary": "Zero-impact bike pulse raiser, cervical/lumbar PT priming, sagittal rotator cuff external rotations, and balanced pressing + scapular-plane lateral raises.",
                    "phases": [
                        {
                            "phaseTitle": "Phase 1: Synovial Pulse Raiser & Clinical PT Warm-Up",
                            "phaseSubtitle": "Warm up tissues + BayLife & Foot/Ankle Specialists Priming (12 mins)",
                            "theme": "pt",
                            "exercises": [
                                ex(v, "stationary_bike", "Stationary Bike Pulse Raiser (Zero Foot Impact)", "Cardio / Knee Synovial Fluid", "1 set", "3 - 4 mins", "Easy Spin", "None",
                                   "Spin at a light, smooth cadence on a recumbent or upright bike to raise core temperature and lubricate knee/hip joints before floor PT.",
                                   "Zero plantar fascia impact compared to treadmill walking."),
                                ex(v, "chin_tucks", "Supine Chin Tucks", "Cervical Spine", "2 sets", "10 reps (5s hold)", "1-5-1-0", "30s",
                                   "Retract head straight back into mat creating a double chin. Keep jaw and shoulders relaxed."),
                                ex(v, "pelvic_tilt_bridge", "Pelvic Tilts to Glute Bridge", "Lumbar / Glutes", "2 sets", "12 reps (3s hold)", "2-3-1-1", "30s",
                                   "Flatten low back into mat, then drive through heels to bridge hips up. Squeeze glutes at top."),
                                ex(v, "towel_calf_stretch", "Seated Towel Calf Stretch", "Gastroc / Plantar Fascia", "2 sets", "30s hold / leg", "Static", "15s",
                                   "Keep knee straight; loop towel around ball of foot and pull gently back toward shin."),
                            ]
                        },
                        {
                            "phaseTitle": "Phase 2: Sagittal Mobility & Rotator Priming",
                            "phaseSubtitle": "Arm-at-side rotator cuff & scapular activation (8 mins)",
                            "theme": "mobility",
                            "exercises": [
                                ex(v, "no_moneys", "Resistance Band 'No Money's'", "Infraspinatus / Teres Minor", "2 sets", "15 reps", "2-1-1-2", "45s",
                                   "Pin elbows to your ribs at 90° with palms up. Rotate forearms outward while squeezing shoulder blades down and back."),
                                ex(v, "cable_er", "Single-Arm Sagittal Cable External Rotation", "Rotator Cuff (Adducted)", "2 sets", "12 reps / arm", "3-0-1-1", "45s",
                                   "Set cable at elbow height. Tuck a rolled towel between your elbow and ribs. Rotate forearm outward away from torso."),
                                ex(v, "wall_slides", "Scapular Wall Slides", "Serratus Anterior / Lower Traps", "2 sets", "10 reps", "2-2-2-0", "45s",
                                   "Forearms against wall; slide arms slowly upward in a V-shape while keeping ribs pulled down and chin tucked."),
                            ]
                        },
                        {
                            "phaseTitle": "Phase 3: Commercial Gym Strength (Push A)",
                            "phaseSubtitle": "Balanced chest, anterior/lateral deltoid & triceps hypertrophy (33 mins)",
                            "theme": "strength",
                            "exercises": [
                                ex(v, "incline_db_press", "30° Incline Dumbbell Press (Neutral/45° Grip)", "Upper Chest / Anterior Delt", "3 sets", "8 - 10 reps", "3-1-1-0", "90s",
                                   "Set bench to a low 30° incline. Angle dumbbells at 45° (or neutral palms-in). Lower slowly over 3 seconds to chest level.",
                                   "Low 30° incline + 45° wrist angle prevents shoulder impingement."),
                                ex(v, "seated_neutral_db_press", "Seated Neutral-Grip DB Shoulder Press", "Shoulders / Triceps", "3 sets", "10 - 12 reps", "3-0-1-1", "90s",
                                   "Sit with back supported on 80° bench. Press dumbbells overhead with palms facing each other. Keep elbows slightly forward in the scapular plane."),
                                ex(v, "scaption_lateral_raise", "Scapular-Plane DB Lateral Raises ('Scaption')", "Lateral Deltoid / Supraspinatus", "3 sets", "12 - 15 reps", "2-1-1-1", "60s",
                                   "Raise light dumbbells outward and 30° forward (in the natural scapular plane) to shoulder height with thumbs slightly angled up.",
                                   "Raising 30° forward instead of straight out to the sides clears the acromion and balances front-delt pressing."),
                                ex(v, "rope_pushdown", "Cable Triceps Rope Pushdown", "Lateral & Medial Triceps", "3 sets", "12 - 15 reps", "3-0-1-2", "60s",
                                   "Pin elbows tightly to your sides. Press rope down and pull ends apart at the bottom for a 2-second peak squeeze."),
                            ]
                        },
                        {
                            "phaseTitle": "Phase 4: PT Cooldown & Plantar Rehab",
                            "phaseSubtitle": "Chest opening & foot cryotherapy (7 mins)",
                            "theme": "cooldown",
                            "exercises": [
                                ex(v, "doorway_pec_stretch", "Doorway Pectoral Stretch", "Anterior Chest / Shoulders", "2 sets", "30s hold / side", "Static", "15s",
                                   "Place forearms on doorframe at 90° and step gently through until a mild chest stretch is felt. Do not force anterior shoulder capsule."),
                                ex(v, "frozen_bottle_roll", "Frozen Water Bottle Plantar Roll", "Plantar Fascia", "1 set", "4 mins / foot", "Slow roll", "None",
                                   "Roll arch firmly over frozen bottle post-workout to calm plantar fascia inflammation."),
                            ]
                        }
                    ]
                },
                {
                    "dayShort": "TUE",
                    "dayName": "Tuesday",
                    "title": "Home PT & Active Recovery",
                    "location": "Home",
                    "duration": "18 Mins",
                    "type": "home",
                    "accent": "#059669",
                    "summary": "Daily BayLife neck/lumbar stabilization and Foot & Ankle Specialists plantar fascia protocol.",
                    "phases": home_pt_phases
                },
                {
                    "dayShort": "WED",
                    "dayName": "Wednesday",
                    "title": "Pull Day (Back, Rear Delts, Biceps & Anti-Rotation Core)",
                    "location": "Commercial Gym",
                    "duration": "60 Mins",
                    "type": "gym",
                    "accent": "#2563eb",
                    "summary": "Thoracic rotation mobility, side-lying sagittal cuff work, 3-angle upper-back pulling, and anti-rotation core stability.",
                    "phases": [
                        {
                            "phaseTitle": "Phase 1: Synovial Pulse Raiser & Clinical PT Warm-Up",
                            "phaseSubtitle": "Warm up tissues + Thoracic, core & plantar priming (12 mins)",
                            "theme": "pt",
                            "exercises": [
                                ex(v, "stationary_bike", "Stationary Bike Pulse Raiser", "Cardio / Joint Warm-Up", "1 set", "3 - 4 mins", "Easy Spin", "None",
                                   "Light spin to increase blood flow and core temperature prior to floor exercises."),
                                ex(v, "prone_cobra", "Prone Cobra / Scapular Squeeze", "Thoracic Extensors / Mid-Back", "2 sets", "10 reps (4s hold)", "1-4-1-0", "30s",
                                   "Lie face down; pinch shoulder blades together and lift hands/chest 2 inches off mat with thumbs pointing up and chin tucked."),
                                ex(v, "deadbug", "Deadbug Core Bracing", "Deep Core / Lumbar Protection", "2 sets", "8 reps / side", "3-1-2-1", "30s",
                                   "Press lower back flat into floor; extend opposite arm and leg slowly while maintaining full core tension."),
                                ex(v, "big_toe_stretch", "Plantar Fascia Big-Toe Stretch", "Plantar Fascia", "2 sets", "30s hold / foot", "Static", "15s",
                                   "Cross foot over knee; pull big toe back toward shin and hold."),
                            ]
                        },
                        {
                            "phaseTitle": "Phase 2: Sagittal Cuff & Thoracic Rotational Mobility",
                            "phaseSubtitle": "Unlock upper-back rotation & prime posterior cuff (8 mins)",
                            "theme": "mobility",
                            "exercises": [
                                ex(v, "side_lying_er", "Side-Lying Dumbbell External Rotation", "Infraspinatus / Teres Minor", "2 sets", "12 reps / arm", "3-0-1-1", "45s",
                                   "Lie on side with top elbow resting on ribs (use small towel roll). Rotate light dumbbell upward to ceiling, then lower over 3 seconds."),
                                ex(v, "thoracic_open_book", "Side-Lying Thoracic 'Open Books'", "Thoracic Spine Rotation", "2 sets", "8 reps / side", "3-2-3-0", "30s",
                                   "Lie on side with knees bent 90°. Open top arm across chest toward floor on the other side, rotating mid-back while hips stay stacked.",
                                   "Restores upper-back rotation so your neck and lower back don't absorb twisting forces."),
                                ex(v, "band_pull_apart", "Resistance Band Pull-Aparts", "Rear Delts / Rhomboids", "2 sets", "15 reps", "2-1-1-2", "45s",
                                   "Hold band at shoulder width with straight arms; pull band apart across chest by squeezing shoulder blades together."),
                            ]
                        },
                        {
                            "phaseTitle": "Phase 3: Commercial Gym Strength (Pull A)",
                            "phaseSubtitle": "Full upper-back balance (row + pulldown + rear delts), biceps & anti-rotation core (33 mins)",
                            "theme": "strength",
                            "exercises": [
                                ex(v, "seated_cable_row", "Seated Neutral-Grip Cable Row", "Rhomboids / Mid-Back / Lats", "3 sets", "10 - 12 reps", "3-1-1-1", "90s",
                                   "Sit tall with chest proud and knees slightly bent. Pull V-handle to torso, pause 1s squeezing shoulder blades, and resist for 3s on return. Do not swing lower back."),
                                ex(v, "lat_pulldown", "Wide-Grip Lat Pulldown (Front Only)", "Latissimus Dorsi", "3 sets", "10 - 12 reps", "3-0-1-1", "90s",
                                   "Lean back slightly (10°). Pull bar smoothly down to upper chest while driving elbows toward hips. NEVER pull behind the neck."),
                                ex(v, "reverse_pec_deck", "Reverse Pec Deck / Rear Delt Machine Fly", "Posterior Deltoids / Mid-Traps", "3 sets", "12 - 15 reps", "2-1-1-2", "60s",
                                   "Sit facing the pad with chest supported. Sweep arms straight back using your rear delts and pause 2 seconds. Balances out pressing volume!"),
                                ex(v, "incline_hammer_curl", "Incline Neutral Dumbbell Hammer Curls", "Biceps / Brachioradialis", "3 sets", "12 reps", "3-0-1-1", "60s",
                                   "Sit back on a 60° incline bench with palms facing each other. Curl upward without swinging elbows forward; neutral grip protects elbow tendons."),
                                ex(v, "pallof_press", "Standing or Half-Kneeling Cable Pallof Press", "Anti-Rotation Core / Lumbar Shield", "2 sets", "10 reps (3s hold) / side", "2-3-2-0", "45s",
                                   "Stand sideways to a chest-height cable. Press handle straight out from sternum and hold 3s while resisting the cable's pull to twist your spine."),
                            ]
                        },
                        {
                            "phaseTitle": "Phase 4: PT Cooldown & Decompression",
                            "phaseSubtitle": "Lat/hamstring lengthening & plantar ice roll (7 mins)",
                            "theme": "cooldown",
                            "exercises": [
                                ex(v, "supine_hamstring_stretch", "Supine Hamstring Towel Stretch", "Hamstrings / Low Back Relief", "2 sets", "30s hold / leg", "Static", "15s",
                                   "Lie on back with towel looped around foot; gently straighten knee until mild stretch in back of thigh."),
                                ex(v, "frozen_bottle_roll", "Frozen Water Bottle Plantar Roll", "Plantar Fascia", "1 set", "4 mins / foot", "Slow roll", "None",
                                   "Slow cooling roll across plantar arch."),
                            ]
                        }
                    ]
                },
                {
                    "dayShort": "THU",
                    "dayName": "Thursday",
                    "title": "Home PT & Active Recovery",
                    "location": "Home",
                    "duration": "18 Mins",
                    "type": "home",
                    "accent": "#059669",
                    "summary": "Daily BayLife neck/lumbar stabilization and Foot & Ankle Specialists plantar fascia protocol.",
                    "phases": home_pt_phases
                },
                {
                    "dayShort": "FRI",
                    "dayName": "Friday",
                    "title": "Leg Day (Squat, Hinge, Curl, Carry & Ankle Rehab)",
                    "location": "Commercial Gym",
                    "duration": "60 Mins",
                    "type": "gym",
                    "accent": "#2563eb",
                    "summary": "Complete lower-body longevity triad (Knee-Friendly Squat + Hip Hinge + Knee-Stabilizing Leg Curl) plus Farmer's Carries and Eccentric Heel Drops.",
                    "phases": [
                        {
                            "phaseTitle": "Phase 1: Synovial Pulse Raiser & Clinical PT Warm-Up",
                            "phaseSubtitle": "Warm up knees + BayLife Knee, Hip & Plantar Priming (12 mins)",
                            "theme": "pt",
                            "exercises": [
                                ex(v, "stationary_bike", "Stationary Bike Pulse Raiser (Knee Lubrication)", "Knee Synovial Fluid / Quads", "1 set", "3 - 4 mins", "Easy Spin", "None",
                                   "Smooth low-resistance cycling to bathe the knee cartilage in synovial fluid before loading."),
                                ex(v, "quad_sets", "Isometric Quad Sets with Towel Roll", "VMO / Quadriceps", "2 sets", "10 reps (5s hold)", "1-5-1-0", "25s",
                                   "Sit with rolled towel under knee; press knee down into towel by contracting quadriceps firmly for 5 seconds."),
                                ex(v, "clamshells", "Side-Lying Hip Clamshells", "Gluteus Medius / Knee Tracking", "2 sets", "15 reps / side", "2-1-1-1", "25s",
                                   "Keep feet touching and open top knee without rolling pelvis back. Warms up lateral hip so knees don't cave inward during squats."),
                                ex(v, "towel_calf_stretch", "Seated Towel Calf Stretch", "Gastroc / Plantar Fascia", "2 sets", "30s hold / leg", "Static", "15s",
                                   "Pre-stretch calf and arch while seated prior to standing leg exercises."),
                            ]
                        },
                        {
                            "phaseTitle": "Phase 2: Hip Capsule & VMO Tracking Mobility",
                            "phaseSubtitle": "Lubricate hips, knees, and ankles (8 mins)",
                            "theme": "mobility",
                            "exercises": [
                                ex(v, "hip_90_90", "90/90 Seated Hip Rotational Flow", "Hip Capsule Rotation", "2 sets", "8 reps / side", "3-2-3-0", "45s",
                                   "Seated with knees at 90°, smoothly rotate legs side-to-side. Frees up hip mobility so your lower back and knees don't compensate."),
                                ex(v, "banded_tke", "Standing Banded Terminal Knee Extensions (TKE)", "Vastus Medialis (VMO)", "2 sets", "15 reps / leg", "2-2-1-0", "45s",
                                   "Loop resistance band behind knee anchored to rack. Straighten knee against band tension and squeeze quad for 2 seconds."),
                                ex(v, "ankle_alphabet", "Seated Ankle Alphabet", "Ankle Joint Lubrication", "2 sets", "A to Z / foot", "Smooth", "15s",
                                   "Trace capital letters A-Z in the air with your foot before loading the lower body."),
                            ]
                        },
                        {
                            "phaseTitle": "Phase 3: Commercial Gym Strength (Legs A — Complete Triad)",
                            "phaseSubtitle": "Squat + RDL Hinge + Knee-Flexion Curl + Loaded Carry + Achilles Drops (33 mins)",
                            "theme": "strength",
                            "exercises": [
                                ex(v, "goblet_squat_box", "Dumbbell Goblet Squat (to 16\" Bench/Box)", "Quads / Glutes / Core", "3 sets", "10 - 12 reps", "3-1-1-0", "90s",
                                   "Hold dumbbell vertically at chest. Sit hips back onto a 16\" flat bench so shins stay vertical. Lightly touch bench for 1s, then drive through heels.",
                                   "Box limits depth to a safe range and prevents anterior knee shear."),
                                ex(v, "db_rdl", "Dumbbell Romanian Deadlift (RDL)", "Hamstrings (Hip Extension) / Glutes", "3 sets", "8 - 10 reps", "3-1-1-0", "90s",
                                   "Soft 15° knee bend. Push hips straight back toward the wall while keeping dumbbells close to shins. Stop at mid-shin with a flat, braced back."),
                                ex(v, "seated_leg_curl", "Seated Leg Curl Machine", "Hamstrings (Knee Flexion & Joint Stability)", "3 sets", "10 - 12 reps", "3-1-1-1", "75s",
                                   "Lock thigh pad snugly above knees. Curl lower legs back, pause 1s, and return slowly over 3s.",
                                   "Strengthening hamstrings at the knee joint directly stabilizes the tibia and protects the meniscus/ACL."),
                                ex(v, "farmers_carry", "Dumbbell Farmer's Carry", "Grip Strength / Core / Hip Stability", "3 sets", "35 - 40 sec walk", "Tall Walk", "60s",
                                   "Hold a pair of moderately heavy dumbbells at your sides. Pull shoulders down and back, brace core, and walk with smooth, controlled steps."),
                                ex(v, "eccentric_heel_drop", "Controlled Stair Eccentric Heel Drops", "Achilles & Calf Complex", "3 sets", "10 reps / side", "4-1-1-0", "60s",
                                   "Hold handrails on step edge. Raise up on TWO feet, shift to ONE foot, and lower heel slowly over 4 seconds below step level.",
                                   "NO explosive or bilateral concentric standing calf raises."),
                            ]
                        },
                        {
                            "phaseTitle": "Phase 4: PT Cooldown & Lumbar/Plantar Relief",
                            "phaseSubtitle": "Spinal decompression & foot cryotherapy (7 mins)",
                            "theme": "cooldown",
                            "exercises": [
                                ex(v, "double_knee_to_chest", "Double Knee-to-Chest Lumbar Stretch", "Lumbar Spine", "2 sets", "30s hold", "Static", "20s",
                                   "Lie on back and hug both knees gently toward chest to open lumbar facet joints."),
                                ex(v, "frozen_bottle_roll", "Frozen Water Bottle Plantar Roll", "Plantar Fascia", "1 set", "4 mins / foot", "Slow roll", "None",
                                   "Essential post-leg-day arch recovery."),
                            ]
                        }
                    ]
                },
                {
                    "dayShort": "SAT",
                    "dayName": "Saturday",
                    "title": "Active Mobility & Tendon Rehab",
                    "location": "Home",
                    "duration": "22 Mins",
                    "type": "home",
                    "accent": "#d97706",
                    "summary": "Weekend full-body joint mobility flow (including thoracic Open Books), eccentric heel drops, and plantar fascia care.",
                    "phases": weekend_sat_phases
                },
                {
                    "dayShort": "SUN",
                    "dayName": "Sunday",
                    "title": "Rest & Decompression Day",
                    "location": "Home",
                    "duration": "10 Mins",
                    "type": "rest",
                    "accent": "#7c3aed",
                    "summary": "Light morning plantar stretches, neck/back decompression, and evening ice bottle roll.",
                    "phases": weekend_sun_phases
                }
            ]
        },
        "weekB": {
            "label": "Week B — Frontal (90°) Plane Focus",
            "description": "Elevated 90° rotator cuff conditioning (Shoulder Horn / Cuban Press) + joint-spared strength variations",
            "days": [
                {
                    "dayShort": "MON",
                    "dayName": "Monday",
                    "title": "Push Day (Frontal Cuff + Landmine, Neutral Press & Scaption)",
                    "location": "Commercial Gym",
                    "duration": "60 Mins",
                    "type": "gym",
                    "accent": "#2563eb",
                    "summary": "Bike warm-up, 90° elevated rotator cuff conditioning (Shoulder Horn & Cuban Press), neutral bench, landmine press, and lateral delts.",
                    "phases": [
                        {
                            "phaseTitle": "Phase 1: Synovial Pulse Raiser & Clinical PT Warm-Up",
                            "phaseSubtitle": "Warm up tissues + Cervical, lumbar & plantar priming (12 mins)",
                            "theme": "pt",
                            "exercises": [
                                ex(v, "stationary_bike", "Stationary Bike Pulse Raiser (Zero Foot Impact)", "Cardio / Joint Lubrication", "1 set", "3 - 4 mins", "Easy Spin", "None",
                                   "Smooth low-resistance spin to elevate tissue temperature before floor PT."),
                                ex(v, "chin_tucks", "Supine Chin Tucks", "Deep Neck Flexors", "2 sets", "10 reps (5s hold)", "1-5-1-0", "30s",
                                   "Retract chin straight down into mat; hold 5 seconds while breathing normally."),
                                ex(v, "bird_dog", "Quadruped Bird-Dog Core Bracing", "Lumbar / Multifidus", "2 sets", "8 reps / side", "2-2-2-0", "30s",
                                   "On hands and knees, extend opposite arm and leg parallel to floor. Hold 2 seconds keeping hips completely level."),
                                ex(v, "towel_calf_stretch", "Seated Towel Calf Stretch", "Gastroc / Plantar Fascia", "2 sets", "30s hold / leg", "Static", "15s",
                                   "Gentle seated dorsiflexion stretch using towel."),
                            ]
                        },
                        {
                            "phaseTitle": "Phase 2: Frontal Plane (90° Abduction) Mobility",
                            "phaseSubtitle": "Overhead rotator cuff & lower trapezius priming (8 mins)",
                            "theme": "mobility",
                            "exercises": [
                                ex(v, "supported_90_90_er", "Supported 90/90 DB External Rotation (Shoulder Horn Style)", "Rotator Cuff at 90°", "2 sets", "12 reps / arm", "3-0-1-1", "45s",
                                   "Sit beside an incline bench adjusted to shoulder height. Rest your elbow on the top of the pad (arm at 90°). Rotate light dumbbell upward to vertical."),
                                ex(v, "cuban_press", "Lightweight Dumbbell Cuban Press", "Infraspinatus / Scapular Control", "2 sets", "8 - 10 reps", "2-1-2-1", "45s",
                                   "With very light dumbbells (3-5 lbs): upright row to 90° -> externally rotate forearms to goalpost position -> press overhead."),
                                ex(v, "prone_ytw", "Prone Incline Y-T-W Scapular Raises", "Lower & Middle Trapezius", "2 sets", "6 cycles", "2-1-2-0", "45s",
                                   "Lie chest-down on 30-45° incline bench. With thumbs up, raise arms into a Y, then T, then W shape to fire lower traps."),
                            ]
                        },
                        {
                            "phaseTitle": "Phase 3: Commercial Gym Strength (Push B)",
                            "phaseSubtitle": "Joint-spared pressing, scapular-plane side delts & triceps (33 mins)",
                            "theme": "strength",
                            "exercises": [
                                ex(v, "flat_neutral_db_press", "Flat Neutral-Grip Dumbbell Bench Press", "Mid Pectorals / Triceps", "3 sets", "8 - 10 reps", "3-1-1-0", "90s",
                                   "Lie on flat bench holding dumbbells with palms facing each other. Lower over 3 seconds keeping elbows tucked 45°; pause 1s, then press up."),
                                ex(v, "landmine_press", "Half-Kneeling Single-Arm Landmine Press", "Anterior Delt / Serratus Anterior", "3 sets", "8 - 10 reps / arm", "3-0-1-1", "75s",
                                   "Kneel on one knee holding the end of an angled landmine barbell at shoulder height. Press upward and forward along its natural arc.",
                                   "The angled path is the gold-standard overhead press for aging shoulders and necks."),
                                ex(v, "scaption_lateral_raise", "Scapular-Plane DB Lateral Raises ('Scaption')", "Lateral Deltoid / Shoulder Health", "3 sets", "12 - 15 reps", "2-1-1-1", "60s",
                                   "Lift dumbbells at a 30° forward angle to shoulder level. Builds lateral deltoid width with zero impingement."),
                                ex(v, "low_to_high_cable_fly", "Low-to-High Incline Cable Flyes", "Upper Pectorals", "2 sets", "12 - 15 reps", "2-1-1-1", "60s",
                                   "Set cables near bottom. Scoop handles upward and inward to collarbone height with palms facing up."),
                                ex(v, "overhead_rope_ext", "Overhead Cable Triceps Rope Extension", "Triceps Long Head", "3 sets", "12 - 15 reps", "3-0-1-1", "60s",
                                   "Set pulley at mid-chest height, face away in a split stance, and extend rope forward/upward while keeping core braced."),
                            ]
                        },
                        {
                            "phaseTitle": "Phase 4: PT Cooldown & Plantar Rehab",
                            "phaseSubtitle": "Posterior capsule stretch & arch cryotherapy (7 mins)",
                            "theme": "cooldown",
                            "exercises": [
                                ex(v, "posterior_shoulder_stretch", "Cross-Body Posterior Shoulder Stretch", "Posterior Deltoid / Capsule", "2 sets", "30s hold / arm", "Static", "15s",
                                   "Pull arm gently across chest at shoulder height while keeping shoulder blade pulled down."),
                                ex(v, "frozen_bottle_roll", "Frozen Water Bottle Plantar Roll", "Plantar Fascia", "1 set", "4 mins / foot", "Slow roll", "None",
                                   "Post-workout frozen bottle arch roll."),
                            ]
                        }
                    ]
                },
                {
                    "dayShort": "TUE",
                    "dayName": "Tuesday",
                    "title": "Home PT & Active Recovery",
                    "location": "Home",
                    "duration": "18 Mins",
                    "type": "home",
                    "accent": "#059669",
                    "summary": "Daily BayLife neck/lumbar stabilization and Foot & Ankle Specialists plantar fascia protocol.",
                    "phases": home_pt_phases
                },
                {
                    "dayShort": "WED",
                    "dayName": "Wednesday",
                    "title": "Pull Day (Chest-Supported Rows, Rear Delts & Anti-Rotation)",
                    "location": "Commercial Gym",
                    "duration": "60 Mins",
                    "type": "gym",
                    "accent": "#2563eb",
                    "summary": "Frontal 90° cuff work, Thread-the-Needle thoracic rotation, spine-unloaded chest-supported rows, rear delts, and Pallof presses.",
                    "phases": [
                        {
                            "phaseTitle": "Phase 1: Synovial Pulse Raiser & Clinical PT Warm-Up",
                            "phaseSubtitle": "Warm up tissues + Neck, core & plantar priming (12 mins)",
                            "theme": "pt",
                            "exercises": [
                                ex(v, "stationary_bike", "Stationary Bike Pulse Raiser", "Cardio / Joint Warm-Up", "1 set", "3 - 4 mins", "Easy Spin", "None",
                                   "Light spin to increase systemic blood flow before floor PT."),
                                ex(v, "levator_scapulae_stretch", "Seated Levator Scapulae Stretch", "Cervical Spine / Upper Traps", "2 sets", "30s hold / side", "Static", "15s",
                                   "Turn head 45° and look down toward armpit to release neck tension before upper-back pulling."),
                                ex(v, "deadbug", "Deadbug Core Bracing", "Deep Core / Lumbar", "2 sets", "8 reps / side", "3-1-2-0", "30s",
                                   "Keep lower back glued to mat while extending opposite limbs."),
                                ex(v, "big_toe_stretch", "Plantar Fascia Big-Toe Stretch", "Plantar Fascia", "2 sets", "30s hold / foot", "Static", "15s",
                                   "Pull great toe gently back toward shin."),
                            ]
                        },
                        {
                            "phaseTitle": "Phase 2: Frontal Plane Mobility & Thoracic Rotation",
                            "phaseSubtitle": "90° cuff rotation, Thread-the-Needle rotation & face pulls (8 mins)",
                            "theme": "mobility",
                            "exercises": [
                                ex(v, "frontal_db_er", "Single-Arm Frontal DB External Rotation (at 90°)", "Rotator Cuff (Abducted)", "2 sets", "10 - 12 reps / arm", "3-0-1-1", "45s",
                                   "Prop elbow at 90° shoulder height on a preacher pad or incline bench top. Rotate forearm from horizontal to vertical."),
                                ex(v, "thread_the_needle", "Quadruped 'Thread the Needle' Thoracic Rotation", "Thoracic Spine Rotation", "2 sets", "8 reps / side", "3-2-3-0", "30s",
                                   "On hands and knees, reach one arm underneath your chest across to the opposite side, then rotate open toward the ceiling."),
                                ex(v, "face_pulls", "Cable Face Pulls with External Rotation", "Rear Delts / External Rotators", "2 sets", "15 reps", "2-1-1-2", "45s",
                                   "Pull rope toward forehead while rotating thumbs backward into a double-biceps pose. Pause 2s at back."),
                            ]
                        },
                        {
                            "phaseTitle": "Phase 3: Commercial Gym Strength (Pull B)",
                            "phaseSubtitle": "Spine-unloaded rows, unilateral pulldowns, rear delts & anti-rotation core (33 mins)",
                            "theme": "strength",
                            "exercises": [
                                ex(v, "chest_supported_db_row", "Chest-Supported Incline Dumbbell Row (30°)", "Rhomboids / Mid-Traps / Lats", "3 sets", "10 - 12 reps", "3-1-1-1", "90s",
                                   "Lie face down on a 30° incline bench. Row dumbbells toward hips while squeezing shoulder blades together. Zero lower-back strain!"),
                                ex(v, "half_kneeling_pulldown", "Half-Kneeling Single-Arm Lat Pulldown", "Latissimus Dorsi / Core", "3 sets", "10 - 12 reps / side", "3-1-1-1", "75s",
                                   "Kneel on floor facing cable stack. Pull single handle down to ribcage while keeping torso tall and glute squeezed."),
                                ex(v, "incline_rear_delt_fly", "Chest-Supported Incline DB Rear Delt Fly", "Posterior Deltoids / Upper Back", "3 sets", "12 - 15 reps", "2-1-1-2", "60s",
                                   "Lie chest-down on a 30° incline bench. Raise light dumbbells out to the sides with thumbs neutral/down to isolate rear delts and posture muscles."),
                                ex(v, "incline_db_curl", "Incline Supinated Dumbbell Biceps Curls", "Biceps Long Head", "3 sets", "10 - 12 reps", "3-0-1-1", "60s",
                                   "Sit back on 60° incline bench; curl dumbbells with palms up, keeping upper arms vertical."),
                                ex(v, "pallof_press", "Half-Kneeling Cable Pallof Press", "Anti-Rotation Core / Spine Stability", "2 sets", "10 reps (3s hold) / side", "2-3-2-0", "45s",
                                   "Kneel sideways to cable stack. Press handle straight out from chest and hold 3s against rotational pull."),
                            ]
                        },
                        {
                            "phaseTitle": "Phase 4: PT Cooldown & Decompression",
                            "phaseSubtitle": "Lat stretch & plantar cryotherapy (7 mins)",
                            "theme": "cooldown",
                            "exercises": [
                                ex(v, "lat_doorframe_stretch", "Doorway Latissimus Stretch", "Lats / Thoracolumbar Fascia", "2 sets", "30s hold / side", "Static", "15s",
                                   "Grip doorframe at chest height and sit hips gently back to lengthen the lats and decompress spine."),
                                ex(v, "frozen_bottle_roll", "Frozen Water Bottle Plantar Roll", "Plantar Fascia", "1 set", "4 mins / foot", "Slow roll", "None",
                                   "Cool down plantar arch."),
                            ]
                        }
                    ]
                },
                {
                    "dayShort": "THU",
                    "dayName": "Thursday",
                    "title": "Home PT & Active Recovery",
                    "location": "Home",
                    "duration": "18 Mins",
                    "type": "home",
                    "accent": "#059669",
                    "summary": "Daily BayLife neck/lumbar stabilization and Foot & Ankle Specialists plantar fascia protocol.",
                    "phases": home_pt_phases
                },
                {
                    "dayShort": "FRI",
                    "dayName": "Friday",
                    "title": "Leg Day (Box Squats, Kickstand RDL, Leg Curl & Carries)",
                    "location": "Commercial Gym",
                    "duration": "60 Mins",
                    "type": "gym",
                    "accent": "#2563eb",
                    "summary": "Ankle dorsiflexion mobilization, vertical-shin box squats, B-stance RDLs, seated hamstring curls, suitcase carries, and eccentric heel drops.",
                    "phases": [
                        {
                            "phaseTitle": "Phase 1: Synovial Pulse Raiser & Clinical PT Warm-Up",
                            "phaseSubtitle": "Warm up knees + VMO, lateral hip & plantar priming (12 mins)",
                            "theme": "pt",
                            "exercises": [
                                ex(v, "stationary_bike", "Stationary Bike Pulse Raiser (Knee Lubrication)", "Knee Synovial Fluid / Quads", "1 set", "3 - 4 mins", "Easy Spin", "None",
                                   "Smooth low-resistance spin on stationary bike to warm up knee and ankle joints."),
                                ex(v, "banded_tke", "Standing Banded Terminal Knee Extensions", "VMO / Patellar Tracking", "2 sets", "15 reps / leg", "2-2-1-0", "30s",
                                   "Straighten knee against band anchored behind knee; hold full quad squeeze for 2s."),
                                ex(v, "clamshells", "Side-Lying Hip Clamshells", "Gluteus Medius / Knee Alignment", "2 sets", "15 reps / side", "2-1-1-1", "30s",
                                   "Lie on side with knees bent 45° and feet touching. Raise top knee without rolling pelvis backward."),
                                ex(v, "towel_calf_stretch", "Seated Towel Calf Stretch", "Gastroc / Plantar Fascia", "2 sets", "30s hold / leg", "Static", "15s",
                                   "Seated towel stretch with straight knee."),
                            ]
                        },
                        {
                            "phaseTitle": "Phase 2: Ankle Joint Flossing & Calf Mobility",
                            "phaseSubtitle": "Unlock ankle dorsiflexion safely (8 mins)",
                            "theme": "mobility",
                            "exercises": [
                                ex(v, "banded_ankle_mob", "Half-Kneeling Banded Ankle Mobilization", "Talocrural Joint Dorsiflexion", "2 sets", "10 reps / ankle", "2-2-2-0", "45s",
                                   "Loop band LOW across front ankle crease (talus bone) pulling backward. Glide knee forward over toes while keeping heel flat."),
                                ex(v, "wall_calf_stretch", "Wall Gastrocnemius & Soleus Stretch", "Calf Complex", "2 sets", "30s each / leg", "Static", "15s",
                                   "Brace hands on wall. Stretch back calf for 30s with knee straight (gastroc), then 30s with knee slightly bent (soleus)."),
                                ex(v, "ankle_alphabet", "Seated Ankle Alphabet", "Ankle Mobility", "2 sets", "A to Z / foot", "Smooth", "15s",
                                   "Trace A-Z smoothly with big toe while seated."),
                            ]
                        },
                        {
                            "phaseTitle": "Phase 3: Commercial Gym Strength (Legs B — Complete Triad)",
                            "phaseSubtitle": "Box Squat + Kickstand Hinge + Knee-Flexion Curl + Suitcase Carry + Heel Drops (33 mins)",
                            "theme": "strength",
                            "exercises": [
                                ex(v, "db_box_squat", "Dumbbell Box Squats (to 16\" Bench)", "Quads / Glutes / Adductors", "3 sets", "8 - 10 reps", "3-2-1-0", "90s",
                                   "Hold dumbbells at sides or goblet style. Sit hips back onto bench keeping shins 100% vertical. Pause 1s on bench with core tight, then stand.",
                                   "Vertical shins eliminate patellofemoral knee pain."),
                                ex(v, "kickstand_rdl", "Kickstand (B-Stance) Dumbbell RDL", "Hamstrings (Hip Extension) / Glutes", "3 sets", "8 - 10 reps / leg", "3-1-1-0", "75s",
                                   "Place rear foot 6 inches behind front heel on toes (acting as a stable kickstand). Put 85% weight on front leg and hinge hips back with flat spine.",
                                   "Targets single-leg hamstring/glute strength without unstable single-leg balancing."),
                                ex(v, "seated_leg_curl", "Seated Leg Curl Machine", "Hamstrings (Knee Flexion & Joint Stability)", "3 sets", "10 - 12 reps", "3-1-1-1", "75s",
                                   "Align knee joint with machine pivot. Lock thigh pad snugly above knees. Curl down, pause 1s, and return slowly over 3s."),
                                ex(v, "suitcase_carry", "Dumbbell Suitcase Carry", "Quadratus Lumborum / Glute Medius / Grip", "3 sets", "35 sec walk / side", "Braced walk", "60s",
                                   "Hold one moderately heavy dumbbell at your side like a suitcase. Walk slowly and tall without leaning or tilting shoulders."),
                                ex(v, "eccentric_heel_drop", "Controlled Stair Eccentric Heel Drops", "Achilles & Plantar Rehab", "3 sets", "10 reps / side", "4-1-1-0", "60s",
                                   "Hold handrail on step. Go up with two feet, lower heel slowly over 4 seconds on one foot."),
                            ]
                        },
                        {
                            "phaseTitle": "Phase 4: PT Cooldown & Lumbar/Plantar Relief",
                            "phaseSubtitle": "Spinal decompression & foot cryotherapy (7 mins)",
                            "theme": "cooldown",
                            "exercises": [
                                ex(v, "double_knee_to_chest", "Double Knee-to-Chest Lumbar Stretch", "Lumbar Spine", "2 sets", "30s hold", "Static", "20s",
                                   "Lie supine and hug knees to chest to relax low back."),
                                ex(v, "frozen_bottle_roll", "Frozen Water Bottle Plantar Roll", "Plantar Fascia", "1 set", "4 mins / foot", "Slow roll", "None",
                                   "Post-session frozen bottle arch roll."),
                            ]
                        }
                    ]
                },
                {
                    "dayShort": "SAT",
                    "dayName": "Saturday",
                    "title": "Active Mobility & Tendon Rehab",
                    "location": "Home",
                    "duration": "22 Mins",
                    "type": "home",
                    "accent": "#d97706",
                    "summary": "Weekend full-body joint mobility flow (including thoracic Open Books), eccentric heel drops, and plantar fascia care.",
                    "phases": weekend_sat_phases
                },
                {
                    "dayShort": "SUN",
                    "dayName": "Sunday",
                    "title": "Rest & Decompression Day",
                    "location": "Home",
                    "duration": "10 Mins",
                    "type": "rest",
                    "accent": "#7c3aed",
                    "summary": "Light morning plantar stretches, neck/back decompression, and evening ice bottle roll.",
                    "phases": weekend_sun_phases
                }
            ]
        }
    }

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Weekly Workout & Clinical PT Schedule</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg-page: #f1f5f9;
      --bg-card: #ffffff;
      --text-main: #0f172a;
      --text-muted: #475569;
      --text-light: #64748b;
      --border: #e2e8f0;
      --primary: #2563eb;
      --primary-dark: #1d4ed8;
      --primary-soft: #eff6ff;
      --pt-color: #059669;
      --pt-soft: #ecfdf5;
      --pt-border: #a7f3d0;
      --mob-color: #d97706;
      --mob-soft: #fffbeb;
      --mob-border: #fde68a;
      --str-color: #2563eb;
      --str-soft: #eff6ff;
      --str-border: #bfdbfe;
      --cool-color: #7c3aed;
      --cool-soft: #f5f3ff;
      --cool-border: #ddd6fe;
      --danger: #dc2626;
      --danger-soft: #fef2f2;
      --shadow-sm: 0 1px 3px rgba(15, 23, 42, 0.06), 0 1px 2px rgba(15, 23, 42, 0.04);
      --shadow-md: 0 4px 12px rgba(15, 23, 42, 0.08);
      --shadow-lg: 0 10px 25px rgba(15, 23, 42, 0.12);
      --radius-md: 12px;
      --radius-lg: 16px;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background-color: var(--bg-page);
      color: var(--text-main);
      line-height: 1.5;
      padding-bottom: 60px;
    }

    /* Auth Gate Screen */
    #auth-gate {
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 20px;
      background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 55%, #1d4ed8 100%);
    }

    .auth-card {
      background: #ffffff;
      border-radius: 20px;
      max-width: 420px;
      width: 100%;
      padding: 36px 30px;
      box-shadow: 0 20px 45px rgba(0, 0, 0, 0.32);
      text-align: center;
    }

    .auth-logo {
      width: 60px;
      height: 60px;
      border-radius: 16px;
      background: #eff6ff;
      color: #2563eb;
      font-size: 1.9rem;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      margin-bottom: 16px;
    }

    .auth-card h1 {
      font-size: 1.4rem;
      font-weight: 800;
      color: #0f172a;
      margin-bottom: 6px;
    }

    .auth-card p {
      font-size: 0.88rem;
      color: #64748b;
      margin-bottom: 24px;
    }

    .form-group {
      text-align: left;
      margin-bottom: 16px;
    }

    .form-group label {
      display: block;
      font-size: 0.8rem;
      font-weight: 700;
      color: #334155;
      margin-bottom: 6px;
      text-transform: uppercase;
      letter-spacing: 0.03em;
    }

    .form-input-wrap {
      position: relative;
    }

    .form-input {
      width: 100%;
      padding: 12px 14px;
      border: 1.5px solid #cbd5e1;
      border-radius: 10px;
      font-size: 0.95rem;
      font-family: inherit;
      color: #0f172a;
      transition: border-color 0.15s ease, box-shadow 0.15s ease;
    }

    .form-input:focus {
      outline: none;
      border-color: #2563eb;
      box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.15);
    }

    .pw-toggle {
      position: absolute;
      right: 12px;
      top: 50%;
      transform: translateY(-50%);
      background: none;
      border: none;
      font-size: 0.78rem;
      font-weight: 600;
      color: #64748b;
      cursor: pointer;
    }

    .auth-submit-btn {
      width: 100%;
      background: linear-gradient(135deg, #2563eb, #1d4ed8);
      color: #ffffff;
      border: none;
      padding: 13px 18px;
      border-radius: 10px;
      font-size: 0.96rem;
      font-weight: 700;
      cursor: pointer;
      transition: transform 0.15s ease, box-shadow 0.15s ease;
      margin-top: 4px;
    }

    .auth-submit-btn:hover {
      transform: translateY(-1px);
      box-shadow: 0 6px 16px rgba(37, 99, 235, 0.3);
    }

    .auth-submit-btn:disabled {
      opacity: 0.65;
      cursor: not-allowed;
    }

    .auth-msg {
      margin-top: 14px;
      padding: 10px 12px;
      border-radius: 8px;
      font-size: 0.84rem;
      font-weight: 500;
      display: none;
      text-align: left;
    }

    .auth-msg.error {
      display: block;
      background: #fef2f2;
      color: #991b1b;
      border: 1px solid #fecaca;
    }

    .auth-msg.success {
      display: block;
      background: #ecfdf5;
      color: #065f46;
      border: 1px solid #a7f3d0;
    }

    .auth-reset-link {
      margin-top: 18px;
      display: inline-block;
      background: none;
      border: none;
      color: #2563eb;
      font-size: 0.82rem;
      font-weight: 600;
      cursor: pointer;
      text-decoration: underline;
    }

    #app-shell {
      display: none;
    }

    /* Top Header */
    .top-header {
      background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 60%, #1d4ed8 100%);
      color: #ffffff;
      padding: 28px 20px 32px;
      box-shadow: var(--shadow-md);
    }

    .header-container {
      max-width: 1120px;
      margin: 0 auto;
    }

    .header-top-row {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 16px;
      margin-bottom: 20px;
    }

    .brand-title {
      font-size: 1.6rem;
      font-weight: 800;
      letter-spacing: -0.02em;
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .brand-subtitle {
      font-size: 0.92rem;
      color: #cbd5e1;
      margin-top: 4px;
    }

    .header-actions {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 8px;
    }

    .safety-btn {
      background: rgba(255, 255, 255, 0.14);
      border: 1px solid rgba(255, 255, 255, 0.28);
      color: #ffffff;
      padding: 8px 14px;
      border-radius: 999px;
      font-size: 0.82rem;
      font-weight: 600;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all 0.2s ease;
      backdrop-filter: blur(6px);
    }

    .safety-btn:hover {
      background: rgba(255, 255, 255, 0.24);
      transform: translateY(-1px);
    }

    /* Week Toggle Bar */
    .week-switcher-wrap {
      background: rgba(15, 23, 42, 0.45);
      border: 1px solid rgba(255, 255, 255, 0.16);
      padding: 6px;
      border-radius: 14px;
      display: inline-flex;
      flex-wrap: wrap;
      gap: 6px;
      width: 100%;
      max-width: 720px;
    }

    .week-tab {
      flex: 1;
      min-width: 220px;
      border: none;
      background: transparent;
      color: #cbd5e1;
      padding: 10px 16px;
      border-radius: 10px;
      font-size: 0.9rem;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.2s ease;
      text-align: center;
    }

    .week-tab.active {
      background: #ffffff;
      color: #0f172a;
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
    }

    .week-tab span {
      display: block;
      font-size: 0.75rem;
      font-weight: 500;
      opacity: 0.8;
      margin-top: 2px;
    }

    /* Main Container */
    .main-container {
      max-width: 1120px;
      margin: -18px auto 0;
      padding: 0 16px;
    }

    /* 7-Day Weekly Schedule Grid */
    .schedule-grid {
      display: grid;
      grid-template-columns: repeat(7, 1fr);
      gap: 10px;
      margin-bottom: 24px;
    }

    @media (max-width: 900px) {
      .schedule-grid {
        grid-template-columns: repeat(4, 1fr);
      }
    }

    @media (max-width: 560px) {
      .schedule-grid {
        grid-template-columns: repeat(2, 1fr);
      }
    }

    .day-card {
      background: var(--bg-card);
      border: 2px solid var(--border);
      border-radius: var(--radius-md);
      padding: 14px 12px;
      cursor: pointer;
      transition: all 0.18s ease;
      box-shadow: var(--shadow-sm);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      text-align: left;
      position: relative;
      overflow: hidden;
    }

    .day-card:hover {
      transform: translateY(-2px);
      box-shadow: var(--shadow-md);
      border-color: #94a3b8;
    }

    .day-card.active {
      border-color: var(--primary);
      background: #ffffff;
      box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.18), var(--shadow-md);
    }

    .day-card-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 8px;
    }

    .day-short {
      font-size: 0.78rem;
      font-weight: 800;
      letter-spacing: 0.06em;
      padding: 3px 8px;
      border-radius: 6px;
      background: #f1f5f9;
      color: #334155;
    }

    .day-card.active .day-short {
      background: var(--primary);
      color: #ffffff;
    }

    .day-badge-type {
      font-size: 0.68rem;
      font-weight: 700;
      text-transform: uppercase;
      padding: 2px 7px;
      border-radius: 999px;
    }

    .badge-gym {
      background: #dbeafe;
      color: #1e40af;
    }

    .badge-home {
      background: #d1fae5;
      color: #065f46;
    }

    .badge-rest {
      background: #ede9fe;
      color: #5b21b6;
    }

    .day-card-title {
      font-size: 0.88rem;
      font-weight: 700;
      color: var(--text-main);
      line-height: 1.3;
      margin-bottom: 8px;
    }

    .day-card-meta {
      font-size: 0.74rem;
      color: var(--text-light);
      font-weight: 500;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }

    /* Selected Day Header Card */
    .day-hero {
      background: var(--bg-card);
      border-radius: var(--radius-lg);
      padding: 24px;
      margin-bottom: 24px;
      box-shadow: var(--shadow-sm);
      border: 1px solid var(--border);
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 20px;
    }

    .day-hero-info h2 {
      font-size: 1.45rem;
      font-weight: 800;
      color: var(--text-main);
      margin-bottom: 6px;
    }

    .day-hero-meta {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      margin-bottom: 10px;
    }

    .meta-pill {
      font-size: 0.8rem;
      font-weight: 600;
      padding: 4px 12px;
      border-radius: 999px;
      background: #f1f5f9;
      color: #334155;
    }

    .day-hero-summary {
      font-size: 0.92rem;
      color: var(--text-muted);
      max-width: 680px;
    }

    /* Progress Widget */
    .progress-box {
      background: #f8fafc;
      border: 1px solid var(--border);
      padding: 14px 18px;
      border-radius: 12px;
      min-width: 230px;
    }

    .progress-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 0.82rem;
      font-weight: 700;
      margin-bottom: 8px;
      color: var(--text-main);
    }

    .progress-bar-bg {
      height: 8px;
      background: #e2e8f0;
      border-radius: 999px;
      overflow: hidden;
      margin-bottom: 8px;
    }

    .progress-bar-fill {
      height: 100%;
      background: linear-gradient(90deg, #2563eb, #10b981);
      width: 0%;
      transition: width 0.3s ease;
    }

    .reset-day-btn {
      background: none;
      border: none;
      color: var(--text-light);
      font-size: 0.75rem;
      font-weight: 600;
      cursor: pointer;
      text-decoration: underline;
    }

    .reset-day-btn:hover {
      color: var(--danger);
    }

    /* Phase Sections */
    .phase-block {
      margin-bottom: 28px;
    }

    .phase-header {
      padding: 14px 20px;
      border-radius: var(--radius-md);
      margin-bottom: 14px;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
    }

    .phase-pt {
      background: var(--pt-soft);
      border-left: 5px solid var(--pt-color);
      color: #064e3b;
    }

    .phase-mobility {
      background: var(--mob-soft);
      border-left: 5px solid var(--mob-color);
      color: #78350f;
    }

    .phase-strength {
      background: var(--str-soft);
      border-left: 5px solid var(--str-color);
      color: #1e3a8a;
    }

    .phase-cooldown {
      background: var(--cool-soft);
      border-left: 5px solid var(--cool-color);
      color: #4c1d95;
    }

    .phase-title {
      font-size: 1.08rem;
      font-weight: 800;
    }

    .phase-subtitle {
      font-size: 0.84rem;
      opacity: 0.85;
      font-weight: 500;
    }

    /* Exercise Cards List */
    .exercise-list {
      display: grid;
      grid-template-columns: 1fr;
      gap: 14px;
    }

    .exercise-card {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      padding: 20px;
      box-shadow: var(--shadow-sm);
      transition: all 0.18s ease;
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    .exercise-card.completed {
      background: #f8fafc;
      border-color: #cbd5e1;
      opacity: 0.78;
    }

    .exercise-card.completed .ex-title {
      text-decoration: line-through;
      color: var(--text-light);
    }

    .ex-top-row {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 14px;
      flex-wrap: wrap;
    }

    .ex-title-group {
      display: flex;
      align-items: flex-start;
      gap: 12px;
      flex: 1;
      min-width: 240px;
    }

    .ex-checkbox {
      width: 22px;
      height: 22px;
      margin-top: 2px;
      accent-color: var(--pt-color);
      cursor: pointer;
      flex-shrink: 0;
    }

    .ex-num {
      font-size: 0.76rem;
      font-weight: 800;
      background: #e2e8f0;
      color: #334155;
      padding: 3px 8px;
      border-radius: 6px;
      margin-top: 2px;
      flex-shrink: 0;
    }

    .ex-title {
      font-size: 1.08rem;
      font-weight: 700;
      color: var(--text-main);
    }

    .ex-target {
      display: inline-block;
      font-size: 0.76rem;
      font-weight: 600;
      color: var(--text-light);
      margin-top: 2px;
    }

    /* Prescription Badges */
    .rx-badges {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }

    .rx-pill {
      background: #f1f5f9;
      border: 1px solid #e2e8f0;
      border-radius: 8px;
      padding: 6px 11px;
      font-size: 0.8rem;
      font-weight: 600;
      color: #1e293b;
      display: flex;
      align-items: center;
      gap: 5px;
    }

    .rx-pill strong {
      color: #64748b;
      font-weight: 600;
      font-size: 0.72rem;
      text-transform: uppercase;
    }

    /* Cues and Safety */
    .ex-cues {
      font-size: 0.92rem;
      color: var(--text-muted);
      background: #f8fafc;
      padding: 12px 14px;
      border-radius: 8px;
      border-left: 3px solid #94a3b8;
    }

    .ex-safety {
      font-size: 0.84rem;
      color: #991b1b;
      background: var(--danger-soft);
      border: 1px solid #fecaca;
      padding: 8px 12px;
      border-radius: 8px;
      font-weight: 500;
    }

    /* Video Actions Footer */
    .ex-video-bar {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      padding-top: 6px;
      border-top: 1px dashed var(--border);
    }

    .video-buttons {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
    }

    .btn-watch-inline {
      background: #dc2626;
      color: #ffffff;
      border: none;
      padding: 8px 14px;
      border-radius: 8px;
      font-size: 0.84rem;
      font-weight: 600;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 7px;
      transition: background 0.15s ease;
    }

    .btn-watch-inline:hover {
      background: #b91c1c;
    }

    .btn-open-yt {
      background: #ffffff;
      color: #1e293b;
      border: 1px solid #cbd5e1;
      padding: 8px 14px;
      border-radius: 8px;
      font-size: 0.84rem;
      font-weight: 600;
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all 0.15s ease;
    }

    .btn-open-yt:hover {
      background: #f1f5f9;
      border-color: #94a3b8;
    }

    .video-credit {
      font-size: 0.76rem;
      color: var(--text-light);
    }

    /* Inline Video Drawer */
    .video-drawer {
      display: none;
      margin-top: 10px;
      background: #0f172a;
      border-radius: 10px;
      overflow: hidden;
    }

    .video-drawer.open {
      display: block;
    }

    .video-iframe-wrap {
      position: relative;
      padding-bottom: 56.25%;
      height: 0;
    }

    .video-iframe-wrap iframe {
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      border: 0;
    }

    /* Modals */
    .modal-backdrop {
      position: fixed;
      inset: 0;
      background: rgba(15, 23, 42, 0.65);
      display: none;
      align-items: center;
      justify-content: center;
      padding: 20px;
      z-index: 1000;
      backdrop-filter: blur(4px);
    }

    .modal-backdrop.open {
      display: flex;
    }

    .modal-card {
      background: #ffffff;
      border-radius: var(--radius-lg);
      max-width: 680px;
      width: 100%;
      max-height: 85vh;
      overflow-y: auto;
      padding: 28px;
      box-shadow: var(--shadow-lg);
    }

    .modal-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 18px;
      padding-bottom: 12px;
      border-bottom: 1px solid var(--border);
    }

    .modal-header h3 {
      font-size: 1.25rem;
      font-weight: 800;
    }

    .close-modal {
      background: #f1f5f9;
      border: none;
      width: 34px;
      height: 34px;
      border-radius: 999px;
      font-size: 1.1rem;
      cursor: pointer;
      font-weight: 700;
    }

    .rule-item {
      padding: 12px 14px;
      border-radius: 10px;
      background: #f8fafc;
      border: 1px solid var(--border);
      margin-bottom: 10px;
    }

    .rule-item h4 {
      font-size: 0.92rem;
      font-weight: 700;
      margin-bottom: 4px;
      color: #0f172a;
    }

    .rule-item p {
      font-size: 0.85rem;
      color: var(--text-muted);
    }

    .rule-danger {
      background: var(--danger-soft);
      border-color: #fecaca;
    }

    .rule-danger h4 {
      color: #991b1b;
    }
  </style>
</head>
<body>

  <!-- Firebase Authentication Gate -->
  <div id="auth-gate">
    <div class="auth-card">
      <div class="auth-logo">🔒</div>
      <h1>Workout &amp; PT Portal</h1>
      <p>Sign in with your private Firebase account to access your weekly schedule.</p>
      <form id="login-form">
        <div class="form-group">
          <label for="login-email">Email Address</label>
          <input id="login-email" type="email" class="form-input" value="ken.pomella@gmail.com" required autocomplete="email" />
        </div>
        <div class="form-group">
          <label for="login-password">Password</label>
          <div class="form-input-wrap">
            <input id="login-password" type="password" class="form-input" placeholder="Enter your password" required autocomplete="current-password" />
            <button type="button" class="pw-toggle" onclick="togglePwVisibility('login-password', this)">Show</button>
          </div>
        </div>
        <button id="login-submit" type="submit" class="auth-submit-btn">Sign In</button>
      </form>
      <div id="auth-feedback" class="auth-msg"></div>
      <button type="button" class="auth-reset-link" id="reset-pw-btn">Forgot or want to change password via email?</button>
    </div>
  </div>

  <!-- Protected Application Shell -->
  <div id="app-shell">
    <!-- Header -->
    <header class="top-header">
      <div class="header-container">
        <div class="header-top-row">
          <div>
            <div class="brand-title">
              <span>🏋️‍♂️</span>
              <span>Clinical PT &amp; Longevity Strength Schedule</span>
            </div>
            <p class="brand-subtitle">Balanced 3-Day Push / Pull / Legs Split + BayLife &amp; Foot/Ankle Specialists Rehab</p>
          </div>
          <div class="header-actions">
            <button class="safety-btn" onclick="toggleSafetyModal(true)">
              <span>🛡️</span>
              <span>Joint Guardrails</span>
            </button>
            <button class="safety-btn" onclick="togglePwModal(true)">
              <span>🔑</span>
              <span>Change Password</span>
            </button>
            <button class="safety-btn" id="signout-btn">
              <span>🚪</span>
              <span>Sign Out</span>
            </button>
          </div>
        </div>

        <!-- Week A / Week B Switcher -->
        <div class="week-switcher-wrap">
          <button id="btn-weekA" class="week-tab active" onclick="selectWeek('weekA')">
            Week A: Sagittal Plane Focus
            <span>Band No Money's • Open Books • Incline DB • Goblet Squat + RDL + Curl</span>
          </button>
          <button id="btn-weekB" class="week-tab" onclick="selectWeek('weekB')">
            Week B: Frontal (90°) Focus
            <span>Shoulder Horn 90/90 • Cuban Press • Landmine • Box Squat + B-Stance RDL</span>
          </button>
        </div>
      </div>
    </header>

    <!-- Main Schedule & Day Content -->
    <main class="main-container">
      <!-- 7-Day Selector Bar -->
      <div id="schedule-grid" class="schedule-grid"></div>

      <!-- Active Day Hero Card -->
      <div id="day-hero" class="day-hero"></div>

      <!-- Active Day Exercise Phases -->
      <div id="phases-container"></div>
    </main>
  </div>

  <!-- Safety & Contraindications Modal -->
  <div id="safety-modal" class="modal-backdrop" onclick="if(event.target===this) toggleSafetyModal(false)">
    <div class="modal-card">
      <div class="modal-header">
        <h3>🛡️ Clinical PT &amp; Longevity Guardrails</h3>
        <button class="close-modal" onclick="toggleSafetyModal(false)">✕</button>
      </div>
      <div class="rule-item rule-danger">
        <h4>❌ Foot &amp; Ankle Contraindications (Strict)</h4>
        <p>Do <strong>NOT</strong> perform bilateral standing heel/calf raises or unassisted single-leg flat-ground balance exercises (crossed out on your Foot &amp; Ankle Specialists sheet). Use seated towel stretches, big-toe stretches, handrail-assisted stair eccentric drops, and frozen water bottle rolls.</p>
      </div>
      <div class="rule-item">
        <h4>🚲 Zero-Impact Synovial Warm-Up</h4>
        <p>Start every gym session with 3–4 minutes of light cycling on a stationary bike to warm up knee/hip synovial fluid without stressing your plantar fascia.</p>
      </div>
      <div class="rule-item">
        <h4>⚖️ 3D Shoulder &amp; Pull-to-Push Balance</h4>
        <p>Pressing is balanced with Scapular-Plane Lateral Raises (30° forward angle) and dedicated Rear Delt / Upper-Back rows on Pull Day so pulling volume slightly exceeds pushing volume.</p>
      </div>
      <div class="rule-item">
        <h4>🦵 Complete Leg Day Triad (Squat + Hinge + Curl + Carry)</h4>
        <p>Every Leg Day includes a vertical-shin Squat, a Hip Hinge (RDL), and a Seated Leg Curl (knee flexion) to stabilize both the kneecap and meniscus, finished with Loaded Carries for core and grip longevity.</p>
      </div>
      <div class="rule-item">
        <h4>🔄 Thoracic Rotation &amp; Anti-Rotation Core</h4>
        <p>Open Books and Thread-the-Needle keep your upper back mobile, while Cable Pallof Presses train your lumbar core to resist twisting forces.</p>
      </div>
    </div>
  </div>

  <!-- Change Password Modal -->
  <div id="pw-modal" class="modal-backdrop" onclick="if(event.target===this) togglePwModal(false)">
    <div class="modal-card" style="max-width: 420px;">
      <div class="modal-header">
        <h3>🔑 Change Password</h3>
        <button class="close-modal" onclick="togglePwModal(false)">✕</button>
      </div>
      <form id="change-pw-form">
        <div class="form-group">
          <label for="new-password">New Password (min 8 chars)</label>
          <div class="form-input-wrap">
            <input id="new-password" type="password" class="form-input" minlength="8" required placeholder="Enter new password" />
            <button type="button" class="pw-toggle" onclick="togglePwVisibility('new-password', this)">Show</button>
          </div>
        </div>
        <button type="submit" class="auth-submit-btn">Update Password</button>
      </form>
      <div id="pw-modal-msg" class="auth-msg"></div>
    </div>
  </div>

  <script>
    const SCHEDULE_DATA = __SCHEDULE_JSON__;

    let currentWeek = localStorage.getItem('workout_week') || 'weekA';
    let currentDayIdx = parseInt(localStorage.getItem('workout_day_idx') || '0', 10);
    let completedMap = JSON.parse(localStorage.getItem('workout_completed_v1') || '{}');

    function togglePwVisibility(inputId, btn) {
      const inp = document.getElementById(inputId);
      if (inp.type === 'password') {
        inp.type = 'text';
        btn.textContent = 'Hide';
      } else {
        inp.type = 'password';
        btn.textContent = 'Show';
      }
    }

    function saveState() {
      localStorage.setItem('workout_week', currentWeek);
      localStorage.setItem('workout_day_idx', String(currentDayIdx));
      localStorage.setItem('workout_completed_v1', JSON.stringify(completedMap));
    }

    function selectWeek(weekKey) {
      currentWeek = weekKey;
      document.getElementById('btn-weekA').classList.toggle('active', weekKey === 'weekA');
      document.getElementById('btn-weekB').classList.toggle('active', weekKey === 'weekB');
      saveState();
      renderAll();
    }

    function selectDay(idx) {
      currentDayIdx = idx;
      saveState();
      renderAll();
    }

    function getCheckKey(weekKey, dayIdx, exId, phaseIdx) {
      return `${weekKey}_d${dayIdx}_p${phaseIdx}_${exId}`;
    }

    function toggleExerciseDone(checkKey) {
      completedMap[checkKey] = !completedMap[checkKey];
      saveState();
      renderDayContent();
      renderScheduleBar();
    }

    function resetCurrentDay() {
      const day = SCHEDULE_DATA[currentWeek].days[currentDayIdx];
      day.phases.forEach((p, pIdx) => {
        p.exercises.forEach(ex => {
          const k = getCheckKey(currentWeek, currentDayIdx, ex.id, pIdx);
          delete completedMap[k];
        });
      });
      saveState();
      renderAll();
    }

    function toggleVideoDrawer(drawerId, videoId) {
      const el = document.getElementById(drawerId);
      if (!el) return;
      const isOpen = el.classList.contains('open');
      if (isOpen) {
        el.classList.remove('open');
        el.innerHTML = '';
      } else {
        el.classList.add('open');
        el.innerHTML = `
          <div class="video-iframe-wrap">
            <iframe
              src="https://www.youtube-nocookie.com/embed/${videoId}?rel=0"
              title="Exercise Demonstration"
              allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
              allowfullscreen>
            </iframe>
          </div>
        `;
      }
    }

    function toggleSafetyModal(show) {
      document.getElementById('safety-modal').classList.toggle('open', show);
    }

    function togglePwModal(show) {
      const modal = document.getElementById('pw-modal');
      modal.classList.toggle('open', show);
      if (!show) {
        const msg = document.getElementById('pw-modal-msg');
        msg.className = 'auth-msg';
        msg.textContent = '';
      }
    }

    function countDayProgress(weekKey, dayIdx) {
      const day = SCHEDULE_DATA[weekKey].days[dayIdx];
      let total = 0;
      let done = 0;
      day.phases.forEach((p, pIdx) => {
        p.exercises.forEach(ex => {
          total++;
          if (completedMap[getCheckKey(weekKey, dayIdx, ex.id, pIdx)]) {
            done++;
          }
        });
      });
      return { total, done };
    }

    function renderScheduleBar() {
      const grid = document.getElementById('schedule-grid');
      const days = SCHEDULE_DATA[currentWeek].days;

      grid.innerHTML = days.map((d, idx) => {
        const isActive = idx === currentDayIdx;
        const prog = countDayProgress(currentWeek, idx);
        const badgeClass = d.type === 'gym' ? 'badge-gym' : (d.type === 'home' ? 'badge-home' : 'badge-rest');
        const badgeLabel = d.type === 'gym' ? 'Gym' : (d.type === 'home' ? 'Home PT' : 'Rest');
        return `
          <button class="day-card ${isActive ? 'active' : ''}" onclick="selectDay(${idx})">
            <div>
              <div class="day-card-top">
                <span class="day-short">${d.dayShort}</span>
                <span class="day-badge-type ${badgeClass}">${badgeLabel}</span>
              </div>
              <div class="day-card-title">${d.title}</div>
            </div>
            <div class="day-card-meta">
              <span>⏱ ${d.duration}</span>
              <span>${prog.done}/${prog.total} ✓</span>
            </div>
          </button>
        `;
      }).join('');
    }

    function renderDayContent() {
      const day = SCHEDULE_DATA[currentWeek].days[currentDayIdx];
      const prog = countDayProgress(currentWeek, currentDayIdx);
      const pct = prog.total > 0 ? Math.round((prog.done / prog.total) * 100) : 0;

      // Render Hero
      const hero = document.getElementById('day-hero');
      hero.innerHTML = `
        <div class="day-hero-info">
          <div class="day-hero-meta">
            <span class="meta-pill">📅 ${day.dayName} (${SCHEDULE_DATA[currentWeek].label})</span>
            <span class="meta-pill">📍 ${day.location}</span>
            <span class="meta-pill">⏱ ${day.duration}</span>
          </div>
          <h2>${day.title}</h2>
          <p class="day-hero-summary">${day.summary}</p>
        </div>
        <div class="progress-box">
          <div class="progress-top">
            <span>Day Progress</span>
            <span>${prog.done} / ${prog.total} (${pct}%)</span>
          </div>
          <div class="progress-bar-bg">
            <div class="progress-bar-fill" style="width: ${pct}%"></div>
          </div>
          <button class="reset-day-btn" onclick="resetCurrentDay()">Reset checkmarks for ${day.dayName}</button>
        </div>
      `;

      // Render Phases
      const container = document.getElementById('phases-container');
      let exCounter = 1;

      container.innerHTML = day.phases.map((phase, pIdx) => {
        const themeClass = `phase-${phase.theme}`;
        const cardsHtml = phase.exercises.map((ex) => {
          const checkKey = getCheckKey(currentWeek, currentDayIdx, ex.id, pIdx);
          const isDone = !!completedMap[checkKey];
          const drawerId = `drawer_${checkKey}`;
          const numStr = exCounter++;

          return `
            <div class="exercise-card ${isDone ? 'completed' : ''}">
              <div class="ex-top-row">
                <div class="ex-title-group">
                  <input
                    type="checkbox"
                    class="ex-checkbox"
                    ${isDone ? 'checked' : ''}
                    onchange="toggleExerciseDone('${checkKey}')"
                    title="Mark exercise complete"
                  />
                  <span class="ex-num">#${numStr}</span>
                  <div>
                    <div class="ex-title">${ex.name}</div>
                    <span class="ex-target">🎯 ${ex.target}</span>
                  </div>
                </div>
                <div class="rx-badges">
                  <div class="rx-pill"><strong>Sets:</strong> ${ex.sets}</div>
                  <div class="rx-pill"><strong>Reps:</strong> ${ex.reps}</div>
                  <div class="rx-pill"><strong>Tempo:</strong> ${ex.tempo}</div>
                  <div class="rx-pill"><strong>Rest:</strong> ${ex.rest}</div>
                </div>
              </div>

              <div class="ex-cues">
                <strong>Form &amp; Clinical Cues:</strong> ${ex.cues}
              </div>

              ${ex.safety ? `<div class="ex-safety">🛡️ <strong>Joint Protection Note:</strong> ${ex.safety}</div>` : ''}

              <div class="ex-video-bar">
                <div class="video-buttons">
                  ${ex.videoId ? `
                    <button class="btn-watch-inline" onclick="toggleVideoDrawer('${drawerId}', '${ex.videoId}')">
                      <span>▶</span>
                      <span>Watch Video Demo</span>
                    </button>
                  ` : ''}
                  <a class="btn-open-yt" href="${ex.videoUrl}" target="_blank" rel="noopener noreferrer">
                    <span>↗</span>
                    <span>Open on YouTube</span>
                  </a>
                </div>
                <div class="video-credit">
                  📺 <em>${ex.videoTitle}</em> (${ex.videoAuthor})
                </div>
              </div>

              <div id="${drawerId}" class="video-drawer"></div>
            </div>
          `;
        }).join('');

        return `
          <section class="phase-block">
            <div class="phase-header ${themeClass}">
              <div class="phase-title">${phase.phaseTitle}</div>
              <div class="phase-subtitle">${phase.phaseSubtitle}</div>
            </div>
            <div class="exercise-list">
              ${cardsHtml}
            </div>
          </section>
        `;
      }).join('');
    }

    function renderAll() {
      document.getElementById('btn-weekA').classList.toggle('active', currentWeek === 'weekA');
      document.getElementById('btn-weekB').classList.toggle('active', currentWeek === 'weekB');
      renderScheduleBar();
      renderDayContent();
    }
  </script>

  <!-- Firebase Authentication Module -->
  <script type="module">
    import { initializeApp } from "https://www.gstatic.com/firebasejs/10.14.1/firebase-app.js";
    import {
      getAuth,
      onAuthStateChanged,
      signInWithEmailAndPassword,
      sendPasswordResetEmail,
      updatePassword,
      signOut
    } from "https://www.gstatic.com/firebasejs/10.14.1/firebase-auth.js";

    const firebaseConfig = {
      apiKey: "AIzaSyBCs9h9GW7Xd8EbHWCs2tI3l7uXa1BbY7o",
      authDomain: "my-workout-routine-5c07f.firebaseapp.com",
      projectId: "my-workout-routine-5c07f",
      storageBucket: "my-workout-routine-5c07f.firebasestorage.app",
      messagingSenderId: "968498040657",
      appId: "1:968498040657:web:6c5d6caecaf662cf7e8d70"
    };

    const app = initializeApp(firebaseConfig);
    const auth = getAuth(app);

    const authGate = document.getElementById('auth-gate');
    const appShell = document.getElementById('app-shell');
    const loginForm = document.getElementById('login-form');
    const loginSubmit = document.getElementById('login-submit');
    const feedback = document.getElementById('auth-feedback');
    const resetPwBtn = document.getElementById('reset-pw-btn');
    const signoutBtn = document.getElementById('signout-btn');
    const changePwForm = document.getElementById('change-pw-form');
    const pwModalMsg = document.getElementById('pw-modal-msg');

    function showFeedback(el, text, type) {
      el.textContent = text;
      el.className = 'auth-msg ' + type;
    }

    onAuthStateChanged(auth, (user) => {
      if (user) {
        authGate.style.display = 'none';
        appShell.style.display = 'block';
        window.renderAll();
      } else {
        appShell.style.display = 'none';
        authGate.style.display = 'flex';
      }
    });

    loginForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      feedback.className = 'auth-msg';
      loginSubmit.disabled = true;
      loginSubmit.textContent = 'Signing in...';

      const email = document.getElementById('login-email').value.trim();
      const password = document.getElementById('login-password').value;

      try {
        await signInWithEmailAndPassword(auth, email, password);
      } catch (err) {
        showFeedback(feedback, 'Invalid email or password. Please try again.', 'error');
      } finally {
        loginSubmit.disabled = false;
        loginSubmit.textContent = 'Sign In';
      }
    });

    resetPwBtn.addEventListener('click', async () => {
      const email = document.getElementById('login-email').value.trim();
      if (!email) {
        showFeedback(feedback, 'Please enter your email address above first.', 'error');
        return;
      }
      try {
        await sendPasswordResetEmail(auth, email);
        showFeedback(feedback, 'Password reset email sent to ' + email + '! Check your inbox.', 'success');
      } catch (err) {
        showFeedback(feedback, 'Could not send reset email: ' + err.message, 'error');
      }
    });

    signoutBtn.addEventListener('click', async () => {
      await signOut(auth);
    });

    changePwForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      const newPw = document.getElementById('new-password').value;
      if (!auth.currentUser) return;
      try {
        await updatePassword(auth.currentUser, newPw);
        showFeedback(pwModalMsg, 'Password updated successfully!', 'success');
        document.getElementById('new-password').value = '';
      } catch (err) {
        showFeedback(pwModalMsg, 'Please sign out and sign back in first, then try changing your password again.', 'error');
      }
    });
  </script>
</body>
</html>
"""

def main():
    videos = load_videos()
    schedule = build_schedule_data(videos)
    schedule_json = json.dumps(schedule, ensure_ascii=False)
    html = HTML_TEMPLATE.replace("__SCHEDULE_JSON__", schedule_json)
    OUTPUT_HTML.write_text(html, encoding="utf-8")
    print(f"Successfully generated Firebase-Auth-protected Weekly Workout Schedule at {OUTPUT_HTML} ({len(html)} bytes)")

if __name__ == "__main__":
    main()
