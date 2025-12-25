# XR Action & Gesture Recognition

Real-time human **action and gesture recognition** system using **Computer Vision and AI**, designed for interactive XR, AR/VR, and intelligent automation applications. This project combines **object detection**, **pose estimation**, and **hand tracking** to recognize human actions live from a webcam feed.

---

## 🚀 Features

- **Real-time webcam-based processing**
- **Person detection** using YOLO (Ultralytics)
- **Pose estimation** using MediaPipe Pose
- **Hand landmark detection** using MediaPipe Hands
- **Action / gesture classification:**
  - Hands Up
  - Left Hand Up
  - Right Hand Up
  - Idle
- **Temporal smoothing** for stable predictions
- **FPS monitoring** for real-time performance
- **Modular, extensible architecture**

---

## 🧠 System Architecture
```
Webcam Input
     │
     ▼
Person Detection (YOLO)
     │
     ▼
Pose + Hand Landmarks (MediaPipe)
     │
     ▼
Action / Gesture Logic
     │
     ▼
Temporal Smoothing
     │
     ▼
Live Visualization + FPS
```

---

## 🛠 Tech Stack

- **Python 3.10+**
- **OpenCV** – video capture & visualization
- **MediaPipe** – pose and hand landmark estimation
- **YOLO (Ultralytics)** – person detection
- **PyTorch** – deep learning backend
- **NumPy** – numerical processing

---

## 📋 Prerequisites

Before running this project, ensure you have:

- Python 3.10 or higher installed
- A working webcam
- CUDA-capable GPU (optional, for better performance)

---

## ⚙️ Installation

### 1️⃣ Clone the repository
```bash
git clone https://github.com/<your-username>/xr-action-gesture-recognition.git
cd xr-action-gesture-recognition
```

### 2️⃣ Create a virtual environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

**Example `requirements.txt`:**
```
opencv-python>=4.8.0
mediapipe>=0.10.0
ultralytics>=8.0.0
torch>=2.0.0
numpy>=1.24.0
```

---

## ▶️ How to Run

### Start the application
```bash
python src/main.py
```

### Controls

- **Press `q`** to quit the application
- The system will display:
  - Live webcam feed
  - Detected person bounding boxes
  - Pose skeleton overlay
  - Hand landmarks
  - Current action/gesture label
  - Real-time FPS counter

---

## 📁 Project Structure
```
xr-action-gesture-recognition/
│
├── src/
│   ├── main.py                 # Main entry point
│   ├── person_detector.py      # YOLO-based person detection
│   ├── pose_estimator.py       # MediaPipe pose estimation
│   ├── hand_tracker.py         # MediaPipe hand tracking
│   ├── action_recognizer.py    # Action/gesture classification logic
│   └── utils.py                # Helper functions
│
├── models/                     # Pre-trained model weights (optional)
├── data/                       # Sample data or recordings
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
└── LICENSE                     # License file
```

---

## 🎥 Demo

📌 **Demo video coming soon**

The application runs in real-time and overlays:
- Pose skeletons
- Hand landmarks
- Detected actions
- FPS performance metrics

---

## 💡 Use Cases

- **XR / VR interaction systems** – Natural gesture-based controls
- **Virtual training & simulation** – Track user movements and poses
- **Gesture-based UI control** – Touchless interfaces
- **Human activity monitoring** – Safety and ergonomics analysis
- **Intelligent automation** – Context-aware robotic systems
- **Vision-based analytics** – Sports, fitness, and rehabilitation

---

## 🔮 Future Improvements

- [ ] More complex action recognition (sit, stand, walk, run)
- [ ] Gesture-based command mapping and customization
- [ ] Model optimization for edge devices / XR headsets
- [ ] Unity / Unreal Engine AR pipeline integration
- [ ] Multi-person tracking and action recognition
- [ ] Real-time 3D skeleton export for XR applications
- [ ] Cloud-based inference API
- [ ] Mobile app support (iOS/Android)

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 🐛 Known Issues

- Performance may vary based on hardware capabilities
- Lighting conditions can affect detection accuracy
- Hand tracking may be less accurate at distance

---

## 📝 Citation

If you use this project in your research or application, please cite:
```bibtex
@software{xr_action_gesture_recognition,
  author = {Your Name},
  title = {XR Action & Gesture Recognition},
  year = {2025},
  url = {https://github.com/<your-username>/xr-action-gesture-recognition}
}
```

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- [MediaPipe](https://google.github.io/mediapipe/) by Google for pose and hand tracking
- [Ultralytics YOLO](https://github.com/ultralytics/ultralytics) for object detection
- [OpenCV](https://opencv.org/) for computer vision utilities

---

## 📧 Contact

For questions or collaboration:

- **Email:** your.email@example.com
- **GitHub:** [@your-username](https://github.com/your-username)
- **LinkedIn:** [Your Name](https://linkedin.com/in/yourprofile)

---

## ⭐ Star this project

If you find this project helpful, please consider giving it a ⭐ on GitHub!

---

**Built with ❤️ for the XR and Computer Vision community**
