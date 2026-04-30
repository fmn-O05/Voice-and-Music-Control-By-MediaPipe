"""Shared utility functions and helper classes."""

import math
import time
from typing import Sequence, Tuple


# ── Distance helpers ──────────────────────────────────────────────────────────

def calculate_distance(p1, p2) -> float:
    """Return the 2-D Euclidean distance between two MediaPipe landmarks."""
    return math.hypot(p2.x - p1.x, p2.y - p1.y)


def calculate_distance_3d(p1: Tuple[float, float, float],
                          p2: Tuple[float, float, float]) -> float:
    """Return the 3-D Euclidean distance between two (x, y, z) tuples."""
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(p1, p2)))


# ── Hand-state detection ──────────────────────────────────────────────────────

def is_hand_open(landmarks: Sequence,
                 ratio: float = 0.4,
                 min_fingers: int = 3) -> bool:
    """
    Return True when at least *min_fingers* fingers are extended.

    A finger is considered open when the tip-to-base distance is greater than
    *ratio* × the palm reference distance (wrist → middle-finger MCP joint).
    """
    finger_tips = [8, 12, 16, 20]   # index, middle, ring, pinky tips
    finger_bases = [5, 9, 13, 17]   # corresponding MCP joints

    palm_dist = calculate_distance(landmarks[0], landmarks[9])
    if palm_dist == 0:
        return False

    open_count = sum(
        1
        for tip, base in zip(finger_tips, finger_bases)
        if calculate_distance(landmarks[tip], landmarks[base]) > palm_dist * ratio
    )
    return open_count >= min_fingers


# ── Cooldown timer ────────────────────────────────────────────────────────────

class Cooldown:
    """Simple one-shot gate that becomes ready after *seconds* have elapsed."""

    def __init__(self, seconds: float) -> None:
        self.seconds = seconds
        self._last: float = 0.0

    def ready(self) -> bool:
        """Return True (and reset the timer) if the cooldown has expired."""
        now = time.monotonic()
        if now - self._last >= self.seconds:
            self._last = now
            return True
        return False
