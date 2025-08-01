import cv2
import mediapipe as mp
import pyautogui  # لمحاكاة ضغطات الكيبورد / To simulate keyboard presses

# تهيئة Mediapipe / Initialize Mediapipe
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(min_detection_confidence=0.8, min_tracking_confidence=0.8)

# دالة لحساب المسافة بين نقطتين (مع مراعاة العمق Z) / Function to calculate distance between two points (considering Z depth)
def calculate_distance_3d(point1, point2):
    return ((point1[0] - point2[0])**2 +
            (point1[1] - point2[1])**2 +
            (point1[2] - point2[2])**2)**0.5

# تشغيل الكاميرا / Start camera
cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, image = cap.read()
    if not success:
        break

    # معالجة الصورة / Process image
    image = cv2.flip(image, 1)
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    results = hands.process(image)
    image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

    if results.multi_hand_landmarks and results.multi_handedness:
        for hand_landmarks, hand_label in zip(results.multi_hand_landmarks, results.multi_handedness):
            # تحديد اليد (Left أو Right) / Identify hand (Left or Right)
            label = hand_label.classification[0].label  # الحصول على اسم اليد / Get hand name

            if label == "Right":  # استخدام اليد اليمنى فقط / Use right hand only
                mp_drawing.draw_landmarks(image, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                # استخراج معالم اليد / Extract hand landmarks
                landmarks = hand_landmarks.landmark
                thumb_tip = (landmarks[4].x, landmarks[4].y, landmarks[4].z)  # طرف الإبهام / Thumb tip
                index_tip = (landmarks[8].x, landmarks[8].y, landmarks[8].z)  # طرف السبابة / Index finger tip
                middle_tip = (landmarks[12].x, landmarks[12].y, landmarks[12].z)  # طرف الوسطى / Middle finger tip
                ring_tip = (landmarks[16].x, landmarks[16].y, landmarks[16].z)  # طرف البنصر / Ring finger tip

                # إيماءة 1: لمس الإبهام للوسطى -> المسار التالي / Gesture 1: Thumb touches middle finger -> Next Track
                if calculate_distance_3d(thumb_tip, middle_tip) < 0.05:
                    pyautogui.press('nexttrack')
                    print("nexttrack")

                # إيماءة 2: لمس الإبهام للسبابة -> تشغيل/إيقاف / Gesture 2: Thumb touches index finger -> Play/Pause
                if calculate_distance_3d(thumb_tip, index_tip) < 0.05:
                    pyautogui.press('playpause')
                    print("playpause")

                # إيماءة 3: لمس الإبهام للبنصر -> المسار السابق / Gesture 3: Thumb touches ring finger -> Previous Track
                if calculate_distance_3d(thumb_tip, ring_tip) < 0.05:
                    pyautogui.press('prevtrack')
                    print("prevtrack")

    # عرض الصورة / Display image
    cv2.imshow('Hand Gesture Control', image)

    if cv2.waitKey(1) & 0xFF == 27:  # اضغط Escape للخروج / Press Escape to exit
        break

cap.release()
cv2.destroyAllWindows()
