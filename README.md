git remote -v
# نظام التحكم بالإيماءات اليدوية — Hand Gesture Control System

نظام للتحكم في مستوى الصوت وتشغيل الوسائط باستخدام إيماءات اليد عبر الكاميرا، مبني على MediaPipe.

---

## المميزات

| الوضع | اليد | الإيماءة | الإجراء |
|-------|------|----------|---------|
| **volume** | أي يد (قابل للضبط) | يد مفتوحة | رفع الصوت |
| **volume** | أي يد (قابل للضبط) | قبضة مغلقة | خفض الصوت |
| **music** | اليد اليمنى | إبهام + سبابة | تشغيل / إيقاف مؤقت |
| **music** | اليد اليمنى | إبهام + وسطى | المسار التالي |
| **music** | اليد اليمنى | إبهام + بنصر | المسار السابق |

---

## هيكل المشروع

```
├── main.py                       # نقطة الدخول
├── requirements.txt
├── gesture_control/
│   ├── __init__.py
│   ├── config.py                 # الثوابت وإعدادات الضبط
│   ├── utils.py                  # دوال مشتركة (مسافات، كشف اليد، مؤقت الكولداون)
│   ├── music_control.py          # وحدة التحكم في الوسائط
│   └── volume_control.py         # وحدة التحكم في الصوت
```

---

## المتطلبات

- Python 3.8+
- Windows (لأن `pycaw` تعمل على Windows فقط)

## التثبيت

```bash
git clone https://github.com/your-username/hand-gesture-control.git
cd hand-gesture-control
pip install -r requirements.txt
```

## الاستخدام

```bash
# التحكم في الصوت (أي يد)
python main.py volume

# التحكم في الصوت (اليد اليسرى فقط)
python main.py volume --hand left

# التحكم في الصوت (اليد اليمنى فقط)
python main.py volume --hand right

# التحكم في الوسائط (اليد اليمنى)
python main.py music
```

اضغط **Q** أو **ESC** للخروج.

---

# Hand Gesture Control System

A computer-vision application that lets you control system volume and media playback using hand gestures captured through a webcam, powered by [MediaPipe](https://mediapipe.dev/).

## Features

| Mode | Hand | Gesture | Action |
|------|------|---------|--------|
| **volume** | Configurable | Open hand | Volume up |
| **volume** | Configurable | Closed fist | Volume down |
| **music** | Right hand | Thumb + index | Play / Pause |
| **music** | Right hand | Thumb + middle | Next track |
| **music** | Right hand | Thumb + ring | Previous track |

## Project Structure

```
├── main.py                       # Entry point
├── requirements.txt
├── gesture_control/
│   ├── __init__.py
│   ├── config.py                 # Tunable constants
│   ├── utils.py                  # Shared helpers (distance, hand state, cooldown)
│   ├── music_control.py          # Media control module
│   └── volume_control.py         # Volume control module
```

## Requirements

- Python 3.8+
- Windows (pycaw is Windows-only)

## Installation

```bash
git clone https://github.com/your-username/hand-gesture-control.git
cd hand-gesture-control
pip install -r requirements.txt
```

## Usage

```bash
# Volume control (any hand)
python main.py volume

# Volume control (left hand only)
python main.py volume --hand left

# Volume control (right hand only)
python main.py volume --hand right

# Media control (right hand)
python main.py music
```

Press **Q** or **ESC** to exit.

