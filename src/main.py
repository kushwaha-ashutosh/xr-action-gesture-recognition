import cv2
import time

from detector import PersonDetector
from pose import PoseEstimator
from action import classify_action


def main():
    cap = cv2.VideoCapture(0)
    detector = PersonDetector()
    pose_estimator = PoseEstimator()

    prev_time = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        persons = detector.detect(frame)

        pose_results, hand_results = pose_estimator.process(frame)
        pose_estimator.draw_landmarks(frame, pose_results, hand_results)

        action = "No Person"
        if pose_results.pose_landmarks:
            action = classify_action(pose_results.pose_landmarks)

        for (x1, y1, x2, y2, conf) in persons:
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

        cv2.putText(
            frame,
            f"Action: {action}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255, 0, 0),
            2
        )

        curr_time = time.time()
        fps = int(1 / (curr_time - prev_time)) if prev_time else 0
        prev_time = curr_time

        cv2.putText(
            frame,
            f"FPS: {fps}",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 255),
            2
        )

        cv2.imshow("XR Action & Gesture Recognition", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
