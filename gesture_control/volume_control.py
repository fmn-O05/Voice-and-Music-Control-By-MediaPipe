"""System volume control via open / closed hand gestures.

  Open hand  → volume up   (left hand by default, configurable)
  Closed fist → volume down

The *hand* argument selects which hand(s) trigger volume changes:
  "left"  – only the user's left hand
  "right" – only the user's right hand
  "both"  – either hand (default)

Note: after the horizontal flip applied to the camera frame,
MediaPipe labels the user's physical left hand as "Left" and
the physical right hand as "Right".
"""

import logging
from ctypes import POINTER, cast

import cv2
import mediapipe as mp
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

from gesture_control.config import (
    CAMERA_INDEX,
    MIN_DETECTION_CONFIDENCE,
    MIN_TRACKING_CONFIDENCE,
    VOLUME_COOLDOWN,
    VOLUME_STEP_DB,
    WINDOW_NAME,
)
from gesture_control.utils import Cooldown, is_hand_open

logger = logging.getLogger(__name__)


def _init_volume():
    """Initialise and return (volume_interface, min_dB, max_dB)."""
    devices = AudioUtilities.GetSpeakers()
    interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    volume = cast(interface, POINTER(IAudioEndpointVolume))
    min_vol, max_vol = volume.GetVolumeRange()[:2]
    return volume, min_vol, max_vol


def run(hand: str = "both") -> None:
    """Start the volume-control loop (blocks until the user presses Q or ESC).

    Args:
        hand: Which hand activates volume control – ``"left"``, ``"right"``,
              or ``"both"``.
    """
    if hand not in ("left", "right", "both"):
        raise ValueError(f"hand must be 'left', 'right', or 'both'; got {hand!r}")

    mp_hands = mp.solutions.hands
    mp_drawing = mp.solutions.drawing_utils

    try:
        volume, min_vol, max_vol = _init_volume()
    except Exception as exc:  # pycaw may fail on non-Windows platforms
        logger.error("Could not initialise audio interface: %s", exc)
        return

    cooldown = Cooldown(VOLUME_COOLDOWN)

    cap = cv2.VideoCapture(CAMERA_INDEX)
    if not cap.isOpened():
        logger.error("Cannot open camera index %d", CAMERA_INDEX)
        return

    try:
        with mp_hands.Hands(
            min_detection_confidence=MIN_DETECTION_CONFIDENCE,
            min_tracking_confidence=MIN_TRACKING_CONFIDENCE,
        ) as hands:
            while cap.isOpened():
                ret, frame = cap.read()
                if not ret:
                    logger.warning("Failed to read frame from camera – stopping")
                    break

                frame = cv2.flip(frame, 1)
                rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                results = hands.process(rgb)

                if results.multi_hand_landmarks and results.multi_handedness:
                    for landmarks, handedness in zip(
                        results.multi_hand_landmarks,
                        results.multi_handedness,
                    ):
                        label = handedness.classification[0].label

                        use = (
                            hand == "both"
                            or (hand == "left"  and label == "Left")
                            or (hand == "right" and label == "Right")
                        )
                        if not use:
                            continue

                        mp_drawing.draw_landmarks(
                            frame, landmarks, mp_hands.HAND_CONNECTIONS
                        )
                        lm = landmarks.landmark

                        if cooldown.ready():
                            current = volume.GetMasterVolumeLevel()
                            if is_hand_open(lm):
                                new_vol = min(current + VOLUME_STEP_DB, max_vol)
                                action, color = "Volume Up ▲", (0, 255, 0)
                                logger.debug("Volume up → %.1f dB", new_vol)
                            else:
                                new_vol = max(current - VOLUME_STEP_DB, min_vol)
                                action, color = "Volume Down ▼", (0, 0, 255)
                                logger.debug("Volume down → %.1f dB", new_vol)
                            volume.SetMasterVolumeLevel(new_vol, None)
                            cv2.putText(
                                frame, action, (10, 50),
                                cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2,
                            )

                        current = volume.GetMasterVolumeLevel()
                        pct = int(
                            ((current - min_vol) / (max_vol - min_vol)) * 100
                        )
                        cv2.putText(
                            frame, f"Volume: {pct}%", (10, 100),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2,
                        )

                cv2.imshow(WINDOW_NAME, frame)

                key = cv2.waitKey(1) & 0xFF
                if key in (ord("q"), ord("Q"), 27):  # Q or ESC
                    break

    finally:
        cap.release()
        cv2.destroyAllWindows()
