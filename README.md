git remote -v
# نظام التحكم بالإيماءات اليدوية (Hand Gesture Control System)

نظام للتحكم في الحاسوب باستخدام إيماءات اليد من خلال الكاميرا، مع ميزات التحكم في الصوت والوسائط.

## المميزات

- **التحكم في الصوت**: ضبط مستوى صوت النظام عن طريق فتح أو إغلاق اليد.
- **التحكم في الوسائط**: التحكم في تشغيل الموسيقى/الفيديو من خلال إيماءات الأصابع المحددة:
  - **تشغيل/إيقاف مؤقت**: لمس الإبهام والسبابة.
  - **المسار التالي**: لمس الإبهام والوسطى.
  - **المسار السابق**: لمس الإبهام والبنصر.

## المتطلبات

- Python 3.7+
- OpenCV
- Mediapipe
- PyAutoGUI
- PyCaw

## التثبيت

1.  قم بنسخ المستودع:
    ```bash
    git clone https://github.com/your-username/hand-gesture-control.git
    cd hand-gesture-control
    ```

2.  قم بتثبيت الحزم المطلوبة:
    ```bash
    pip install -r requirements.txt
    ```

## الاستخدام

-   **لتشغيل التحكم في الصوت (اليد اليمنى فقط)**:
    ```bash
    python "onlyvoice control.py"
    ```
-   **لتشغيل التحكم في الصوت (أي يد)**:
    ```bash
    python onlyvoiceR&L-control.py
    ```
-   **لتشغيل التحكم في الموسيقى**:
    ```bash
    python onlymusic.py
    ```

---

# Hand Gesture Control System

A computer vision application that allows users to control system volume and media playback using hand gestures captured through a webcam.

## Features

-   **Volume Control**: Adjust system volume by opening or closing your hand.
-   **Media Control**: Control music/video playback with specific finger gestures:
    -   **Play/Pause**: Touch thumb and index finger.
    -   **Next Track**: Touch thumb and middle finger.
    -   **Previous Track**: Touch thumb and ring finger.

## Requirements

-   Python 3.7+
-   OpenCV
-   Mediapipe
-   PyAutoGUI
-   PyCaw

## Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/your-username/hand-gesture-control.git
    cd hand-gesture-control
    ```

2.  Install the required packages:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

-   **To run volume control (Right Hand Only)**:
    ```bash
    python "onlyvoice control.py"
    ```
-   **To run volume control (Any Hand)**:
    ```bash
    python onlyvoiceR&L-control.py
    ```
-   **To run music control**:
    ```bash
    python onlymusic.py
    ```
