"""Central configuration and tunable constants."""

# ── MediaPipe detection quality ──────────────────────────────────────────────
MIN_DETECTION_CONFIDENCE: float = 0.8
MIN_TRACKING_CONFIDENCE: float = 0.8

# ── Camera ───────────────────────────────────────────────────────────────────
CAMERA_INDEX: int = 0

# ── Pinch-gesture threshold (normalised hand-coordinate units) ───────────────
PINCH_THRESHOLD: float = 0.05

# ── Open-hand detection ──────────────────────────────────────────────────────
# A finger is considered "open" when its tip-to-base distance exceeds this
# fraction of the palm reference distance.
HAND_OPEN_RATIO: float = 0.4
MIN_FINGERS_OPEN: int = 3

# ── Cooldowns (seconds) ──────────────────────────────────────────────────────
# Minimum time between successive media-key presses.
GESTURE_COOLDOWN: float = 0.5
# Minimum time between successive volume changes.
VOLUME_COOLDOWN: float = 0.15

# ── Volume control step ──────────────────────────────────────────────────────
# How many dB to raise / lower per cooldown tick.
VOLUME_STEP_DB: float = 1.5

# ── UI ───────────────────────────────────────────────────────────────────────
WINDOW_NAME: str = "Hand Gesture Control"
