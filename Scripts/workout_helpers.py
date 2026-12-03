import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
OUTPUT_DIR = os.path.join(PROJECT_ROOT, "Output")
IMAGES_DIR = os.path.join(OUTPUT_DIR, "images")
TARGET_SCRIPT = os.path.join(SCRIPT_DIR, "generate_workout_app.py")

def build_card(title, badge_type, badge_source, target_tag, rx_list, cues, safety, timer_s, svg_inner):
    rx_html = "".join([f'<div class="rx-item"><span class="rx-label">{lbl}</span><span class="rx-val">{val}</span></div>' for lbl, val in rx_list])
    badge_cls = badge_type.lower().replace(' ', '-').replace('&', 'and').replace('(', '').replace(')', '').replace('/', '-').replace('°', '')
    return f"""
        <div class="exercise-card">
          <div class="card-media">
            <span class="media-badge badge-{badge_cls}">{badge_type}</span>
            <div class="svg-diagram-wrapper">
              <svg viewBox="0 0 320 200" width="100%" height="100%">
                {svg_inner}
              </svg>
            </div>
            <span class="media-source">{badge_source}</span>
          </div>
          <div class="card-body">
            <div class="card-title-row">
              <div class="card-title">{title}</div>
              <span class="target-tag">{target_tag}</span>
            </div>
            <div class="rx-grid">
              {rx_html}
            </div>
            <div class="cues-box">
              <strong>Form Cues:</strong> {cues}
            </div>
            <div class="safety-note">
              🛡️ {safety}
            </div>
            <div class="card-footer">
              <label class="check-wrapper"><input type="checkbox"> Done</label>
              <button class="btn-timer-trigger" onclick="startTimer({timer_s})">⏱️ {timer_s}s Rest</button>
            </div>
          </div>
        </div>
    """
