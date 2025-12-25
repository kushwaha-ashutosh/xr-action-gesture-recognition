def classify_action(pose_landmarks):
    if not pose_landmarks:
        return "No Person"

    landmarks = pose_landmarks.landmark

    left_wrist = landmarks[15]
    right_wrist = landmarks[16]
    nose = landmarks[0]

    if left_wrist.y < nose.y and right_wrist.y < nose.y:
        return "Hands Up"

    if left_wrist.y < nose.y:
        return "Left Hand Up"

    if right_wrist.y < nose.y:
        return "Right Hand Up"

    return "Idle"
