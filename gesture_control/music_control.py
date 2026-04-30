"""Media / music playback control via right-hand pinch gestures.

Gestures (right hand, after horizontal flip):
  Thumb ↔ Index  finger  → Play / Pause
  Thumb ↔ Middle finger  → Next track
  Thumb ↔ Ring   finger  → Previous track
"""

import logging

import cv2
import mediapipe as mp
import pyautogui

from gesture_control.config import (
    CAMERA_INDEX,
    GESTURE_COOLDOWN,
    MIN_DETECTION_CONFIDENCE,
    MIN_TRACKING_CONFIDENCE,
    PINCH_THRESHOLD,
    WINDOW_NAME,
)
from gesture_control.utils import Cooldown, calculate_distance_3d

logger = logging.getLogger(__name__)


def run() -> None:
    """Start the music-control loop (blocks until the user presses ESC)."""
    mp_hands = mp.solutions.hands
    mp_drawing = mp.solutions.drawing_utils

    cooldown_play = Cooldown(GESTURE_COOLDOWN)
    cooldown_next = Cooldown(GESTURE_COOLDOWN)
    cooldown_prev = Cooldown(GESTURE_COOLDOWN)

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
                success, image = cap.read()
                if not success:
                    logger.warning("Failed to read frame from camera – stopping")
                    break

                image = cv2.flip(image, 1)
                rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
                results = hands.process(rgb)

                if results.multi_hand_landmarks and results.multi_handedness:
                    for landmarks, handedness in zip(
                        results.multi_hand_landmarks,
                        results.multi_handedness,
                    ):
                        # After the horizontal flip, MediaPipe reports the
                        # user's physical right hand as "Right".
                        if handedness.classification[0].label != "Right":
                            continue

                        mp_drawing.draw_landmarks(
                            image, landmarks, mp_hands.HAND_CONNECTIONS
                        )
                        lm = landmarks.landmark

                        thumb  = (lm[4].x,  lm[4].y,  lm[4].z)
                        index  = (lm[8].x,  lm[8].y,  lm[8].z)
                        middle = (lm[12].x, lm[12].y, lm[12].z)
                        ring   = (lm[16].x, lm[16].y, lm[16].z)

                        if (
                            calculate_distance_3d(thumb, index) < PINCH_THRESHOLD
                            and cooldown_play.ready()
                        ):
                            pyautogui.press("playpause")
                            logger.info("▶/⏸  Play / Pause")

                        elif (
                            calculate_distance_3d(thumb, middle) < PINCH_THRESHOLD
                            and cooldown_next.ready()
                        ):
                            pyautogui.press("nexttrack")
                            logger.info("⏭  Next track")

                        elif (
                            calculate_distance_3d(thumb, ring) < PINCH_THRESHOLD
                            and cooldown_prev.ready()
                        ):
                            pyautogui.press("prevtrack")
                            logger.info("⏮  Previous track")

                cv2.imshow(WINDOW_NAME, image)

                if cv2.waitKey(1) & 0xFF == 27:  # ESC
                    break

    finally:
        cap.release()
        cv2.destroyAllWindows()
