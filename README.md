# Smart Gesture Control System

A real-time computer interaction system that allows users to control mouse movements and perform computer actions using hand gestures. The system uses **MediaPipe** for hand landmark detection, **OpenCV** for real-time video processing, and **PyAutoGUI** for controlling the computer mouse.

## 📌 Overview

The **Smart Gesture Control System** provides a touch-free way to interact with a computer using hand gestures.

The webcam captures the user's hand movements in real time. MediaPipe detects the hand and identifies key landmarks such as fingertips and joints. These landmarks are processed to recognize specific gestures, which are then converted into corresponding mouse actions.

The system is designed to provide a simple, intuitive, and hands-free computer interaction experience.

## ✨ Features

* 🖱️ Control mouse cursor using hand movement
* 👆 Perform mouse clicks using hand gestures
* ✋ Real-time hand detection and tracking
* 🎯 Smooth cursor movement using coordinate smoothing
* 📐 Dedicated control area for improved cursor accuracy
* ⚡ Real-time FPS display
* 🔒 PyAutoGUI fail-safe for safer operation
* 🎥 Webcam-based interaction without additional hardware

## 🛠️ Technologies Used

| Technology    | Purpose                                     |
| ------------- | ------------------------------------------- |
| **Python**    | Core programming language                   |
| **OpenCV**    | Webcam access and image processing          |
| **MediaPipe** | Hand detection and landmark tracking        |
| **PyAutoGUI** | Mouse and computer interaction              |
| **NumPy**     | Coordinate mapping and numerical operations |

## ⚙️ System Workflow

```text
Webcam
   ↓
Capture Video Frames
   ↓
OpenCV Processing
   ↓
MediaPipe Hand Detection
   ↓
Hand Landmark Extraction
   ↓
Gesture Recognition
   ↓
Coordinate Mapping & Smoothing
   ↓
PyAutoGUI
   ↓
Mouse Action
```

## 🖐️ How It Works

1. The webcam continuously captures video frames.
2. OpenCV processes the captured frames.
3. MediaPipe detects the user's hand and identifies its landmarks.
4. Relevant landmarks, such as the index finger and thumb, are tracked.
5. The index finger position is mapped from camera coordinates to screen coordinates.
6. Smoothing is applied to reduce cursor movement and improve stability.
7. Recognized gestures are converted into mouse actions using PyAutoGUI.

## 📂 Project Structure

```text
Smart-Gesture-Control-System/
│
├── main.py
├── hand_tracker.py
├── mouse_control.py
├── requirements.txt
├── README.md
│
└── assets/
    └── screenshots/
```

> The project structure may vary depending on the final implementation.

## 💻 Requirements

* Python 3.10 or above
* Webcam
* Windows/Linux/macOS
* Working internet connection for installing dependencies

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/Smart-Gesture-Control-System.git
```

### 2. Navigate to the project directory

```bash
cd Smart-Gesture-Control-System
```

### 3. Install the required libraries

```bash
pip install opencv-python mediapipe pyautogui numpy
```

Or, if a `requirements.txt` file is available:

```bash
pip install -r requirements.txt
```

## ▶️ Running the Project

Run the main Python file:

```bash
python main.py
```

The webcam will start and the system will begin detecting hand gestures.

Move your hand within the defined control area to control the mouse cursor.

## 🎯 Gesture Controls

| Gesture / Movement                | Action                  |
| --------------------------------- | ----------------------- |
| Index finger movement             | Move mouse cursor       |
| Index finger + thumb gesture      | Mouse click             |
| Hand movement within control area | Control cursor position |

> Gesture mappings can be modified according to the implementation.

## 🎯 Key Implementation Concepts

### Hand Landmark Detection

MediaPipe identifies important points on the hand, including fingertips and joints. These landmarks provide the coordinates required for gesture recognition and interaction.

### Coordinate Mapping

The hand coordinates obtained from the webcam are mapped to the computer screen coordinates so that hand movement corresponds to cursor movement.

### Cursor Smoothing

A smoothing technique is applied between the previous and current cursor positions to reduce unwanted shaking and provide more natural mouse movement.

### Control Area

A defined region within the webcam frame is used as the interaction area. This helps improve control and prevents unnecessary cursor movement when the hand is outside the intended region.

## 🔒 Safety

The project uses the PyAutoGUI fail-safe mechanism. If the cursor is moved to the designated screen corner, PyAutoGUI can trigger its fail-safe behavior and stop mouse automation.

## 🚀 Future Enhancements

The system can be further improved by adding:

* Left and right mouse click gestures
* Double-click gesture
* Drag-and-drop gesture
* Scrolling using hand gestures
* Volume and brightness control
* Customizable gesture mappings
* Multi-hand gesture support
* Improved gesture recognition using machine learning
* Voice and gesture combined interaction
* Better robustness under different lighting conditions

## 📊 Applications

The Smart Gesture Control System can be useful for:

* Touch-free computer interaction
* Accessibility applications
* Smart interfaces
* Human-computer interaction research
* Presentation control
* Educational demonstrations
* Interactive systems

## 🔮 Future Scope

The project can be extended into a complete **gesture-based human-computer interaction platform** capable of controlling different system functions through customized hand gestures.

Integration with machine learning and deep learning models could further improve gesture recognition accuracy and allow the system to recognize a larger number of dynamic gestures.

## 👨‍💻 Author

**Ram Maheswar Reddy**

Computer Engineering
Marwadi University

## 📄 License

This project is developed for **academic and educational purposes**.

---

⭐ If you find this project useful, consider giving the repository a star!

