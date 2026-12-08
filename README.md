<h1 align="center">🏋️ AI Fitness Pose Counter</h1>
<p align="center">
  <img src="https://img.shields.io/badge/MediaPipe-Pose-0097A7?style=for-the-badge&logo=google&logoColor=white"/>
  <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white"/>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge"/>
</p>

<p align="center">Your webcam becomes a personal trainer: it tracks 33 body landmarks and counts reps automatically.</p>

## 💪 Supported exercises
| Exercise | Joint angle tracked |
|---|---|
| Squat | hip – knee – ankle |
| Push-up | shoulder – elbow – wrist |
| Biceps curl | shoulder – elbow – wrist |

## 🚀 Usage
```bash
pip install -r requirements.txt
python trainer.py --exercise squat          # webcam
python trainer.py --exercise pushup --source workout.mp4
```
Press **q** to quit.

## 🧠 How it works
MediaPipe Pose → joint angle (vector math) → finite-state machine (`up` ↔ `down`) → rep counted on each full cycle.

## 📄 License
MIT © Sherzodjon Jorayev
