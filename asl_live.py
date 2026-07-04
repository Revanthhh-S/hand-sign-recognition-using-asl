import cv2
import mediapipe as mp
import numpy as np
import joblib
import time

# Load trained model
model = joblib.load("asl_alphabet_model.pkl")

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

cap = cv2.VideoCapture(0)

sentence = ""
current_letter = ""
letter_start_time = 0
hold_time_required = 1.0


while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    predicted_letter = ""
    hold_progress = 0

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:

            mp_drawing.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            row = []

            for lm in hand_landmarks.landmark:
                row.extend([lm.x, lm.y, lm.z])

            row = np.array(row).reshape(1, -1)

            predicted_letter = model.predict(row)[0]

    # Hold detection logic
    if predicted_letter != "":
        if predicted_letter == current_letter:
            elapsed = time.time() - letter_start_time
            hold_progress = min(elapsed / hold_time_required, 1)

            if elapsed > hold_time_required:
                if sentence == "" or not sentence.endswith(predicted_letter):
                    sentence += predicted_letter
                letter_start_time = time.time()
        else:
            current_letter = predicted_letter
            letter_start_time = time.time()
    else:
        current_letter = ""

    # ===== UI =====
    cv2.rectangle(frame, (0, 0), (w, 120), (30, 30, 30), -1)

    cv2.putText(frame,
                f"Predicted:",
                (20, 35),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (200, 200, 200),
                1)

    cv2.putText(frame,
                predicted_letter,
                (20, 70),
                cv2.FONT_HERSHEY_SIMPLEX,
                1.2,
                (0, 255, 0),
                3)
    cv2.putText(frame,
                sentence,
                (200, 70),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (255, 255, 255),
                2)
    cv2.imshow("ASL Live Recognition", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('q'):
        break
    if key == ord('c'):
        sentence = ""

cap.release()
cv2.destroyAllWindows()