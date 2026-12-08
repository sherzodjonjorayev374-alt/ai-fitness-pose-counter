"""AI fitness trainer: real-time rep counter using MediaPipe Pose."""
import argparse

import cv2
import mediapipe as mp
import numpy as np

mp_pose, mp_draw = mp.solutions.pose, mp.solutions.drawing_utils
L = mp_pose.PoseLandmark

# exercise -> (joint triplet, angle when "down", angle when "up")
EXERCISES = {
    "squat": ((L.LEFT_HIP, L.LEFT_KNEE, L.LEFT_ANKLE), 90, 160),
    "pushup": ((L.LEFT_SHOULDER, L.LEFT_ELBOW, L.LEFT_WRIST), 90, 160),
    "curl": ((L.LEFT_SHOULDER, L.LEFT_ELBOW, L.LEFT_WRIST), 40, 150),
}


def angle(a, b, c):
    a, b, c = map(np.array, (a, b, c))
    ba, bc = a - b, c - b
    cos = np.dot(ba, bc) / (np.linalg.norm(ba) * np.linalg.norm(bc) + 1e-6)
    return float(np.degrees(np.arccos(np.clip(cos, -1.0, 1.0))))


class RepCounter:
    def __init__(self, down, up, curl=False):
        self.down, self.up, self.curl = down, up, curl
        self.stage, self.reps = None, 0

    def update(self, ang):
        # For curls the "work" phase is a small angle; for squat/pushup it's the return to extension.
        if ang > self.up:
            if self.curl:
                self.stage = "down"
            elif self.stage == "down":
                self.reps += 1
                self.stage = "up"
            else:
                self.stage = "up"
        elif ang < self.down:
            if self.curl and self.stage == "down":
                self.reps += 1
                self.stage = "up"
            elif not self.curl:
                self.stage = "down"
        return self.reps


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exercise", choices=EXERCISES, default="squat")
    ap.add_argument("--source", default="0")
    a = ap.parse_args()
    joints, down, up = EXERCISES[a.exercise]
    counter = RepCounter(down, up, curl=a.exercise == "curl")
    cap = cv2.VideoCapture(int(a.source) if a.source.isdigit() else a.source)

    with mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5) as pose:
        while cap.isOpened():
            ok, frame = cap.read()
            if not ok:
                break
            res = pose.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
            if res.pose_landmarks:
                lm = res.pose_landmarks.landmark
                pts = [(lm[j].x, lm[j].y) for j in joints]
                ang = angle(*pts)
                counter.update(ang)
                h, w = frame.shape[:2]
                cv2.putText(frame, f"{int(ang)} deg", (int(pts[1][0] * w), int(pts[1][1] * h)),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
                mp_draw.draw_landmarks(frame, res.pose_landmarks, mp_pose.POSE_CONNECTIONS)
            cv2.rectangle(frame, (0, 0), (300, 80), (30, 30, 30), -1)
            cv2.putText(frame, f"{a.exercise.upper()}  REPS: {counter.reps}", (10, 35),
                        cv2.FONT_HERSHEY_DUPLEX, 0.9, (0, 255, 120), 2)
            cv2.putText(frame, f"STAGE: {counter.stage or '-'}", (10, 68), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (220, 220, 220), 2)
            cv2.imshow("AI Fitness Trainer", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
