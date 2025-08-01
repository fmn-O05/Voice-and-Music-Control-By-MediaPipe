import cv2
import mediapipe as mp
import math
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from ctypes import cast, POINTER

# إعداد Mediapipe / Mediapipe Setup
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.9, min_tracking_confidence=0.9)
mp_drawing = mp.solutions.drawing_utils

# إعداد التحكم في الصوت / Audio Control Setup
devices = AudioUtilities.GetSpeakers()
interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
volume = cast(interface, POINTER(IAudioEndpointVolume))

# جلب نطاق الصوت / Get Volume Range
min_vol, max_vol = volume.GetVolumeRange()[:2]

# فتح الكاميرا / Open Camera
cap = cv2.VideoCapture(0)

def calculate_distance(point1, point2):
    """
    حساب المسافة بين نقطتين باستخدام النظرية الإقليدية.
    Calculate the Euclidean distance between two points.
    """
    return math.hypot(point2.x - point1.x, point2.y - point1.y)

def is_hand_open(landmarks):
    """
    تحديد ما إذا كانت اليد مفتوحة باستخدام المسافات النسبية بين أطراف الأصابع وقواعدها.
    Determine if the hand is open using the relative distances between fingertips and their bases.
    """
    fingers_open = 0
    finger_tips = [8, 12, 16, 20]  # أطراف الأصابع / Finger tips
    finger_bases = [5, 9, 13, 17]  # قواعد الأصابع / Finger bases

    # حساب المسافة بين راحة اليد والمعصم (نقطة 0 ونقطة 9) / Calculate distance between palm center and wrist (points 0 and 9)
    palm_base_distance = calculate_distance(landmarks[0], landmarks[9])

    for tip, base in zip(finger_tips, finger_bases):
        # حساب المسافة بين طرف وقاعدة كل إصبع / Calculate distance between tip and base of each finger
        finger_distance = calculate_distance(landmarks[tip], landmarks[base])

        # مقارنة المسافة مع نسبة من مسافة راحة اليد / Compare distance with a proportion of the palm distance
        if finger_distance > palm_base_distance * 0.4:  # نسبة 40% يمكن تعديلها / 40% threshold can be adjusted
            fingers_open += 1

    # اليد تعتبر مفتوحة إذا كان 3 أصابع على الأقل مفتوحة / Hand is considered open if at least 3 fingers are open
    return fingers_open >= 3

# بدء الفيديو / Start video loop
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        print("فشل في قراءة الإطار من الكاميرا.")
        break

    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb_frame)

    if result.multi_hand_landmarks and result.multi_handedness:
        for hand_landmarks, hand_label in zip(result.multi_hand_landmarks, result.multi_handedness):
            # تحديد اليد (Left أو Right) / Identify hand (Left or Right)
            label = hand_label.classification[0].label  # الحصول على اسم اليد / Get hand name

            if label == "Left":  # استخدام اليد اليمنى فقط / Using right hand only (due to flipped image)
                mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

                landmarks = hand_landmarks.landmark

                # التحكم في الصوت بناءً على حالة اليد (مفتوحة أو مغلقة) / Control volume based on hand state (open or closed)
                if is_hand_open(landmarks):  # إذا كانت اليد مفتوحة / If hand is open
                    current_volume = volume.GetMasterVolumeLevel()
                    new_volume = min(current_volume + 0.5, max_vol)  # زيادة الصوت / Increase volume
                    volume.SetMasterVolumeLevel(new_volume, None)
                    cv2.putText(frame, "Right Hand Open: Volume Up", (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                else:  # إذا كانت اليد مغلقة / If hand is closed
                    current_volume = volume.GetMasterVolumeLevel()
                    new_volume = max(current_volume - 0.5, min_vol)  # خفض الصوت / Decrease volume
                    volume.SetMasterVolumeLevel(new_volume, None)
                    cv2.putText(frame, "Right Hand Closed: Volume Down", (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

                # عرض نسبة الصوت / Display volume percentage
                current_volume = volume.GetMasterVolumeLevel()
                volume_percent = int(((current_volume - min_vol) / (max_vol - min_vol)) * 100)
                cv2.putText(frame, f'Volume: {volume_percent}%', (10, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)

    # عرض الإطار / Show frame
    cv2.imshow('Volume Control', frame)

    # الضغط على "q" للخروج / Press 'q' to exit
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q') or key == ord('z'):  # إضافة خيار "z" للخروج / Add 'z' as an exit option
        break

cap.release()
cv2.destroyAllWindows()
