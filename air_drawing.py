import cv2
import numpy as np
import mediapipe as mp
import time

# ==============================
# INITIALIZATION
# ==============================
cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

canvas = np.zeros((720, 1280, 3), dtype=np.uint8)

prev_x, prev_y = 0, 0
draw = False
mode = "PAUSE"

p_time = 0

# ==============================
# MAIN LOOP
# ==============================
while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            lm_list = []
            h, w, _ = frame.shape

            for lm in hand_landmarks.landmark:
                lm_list.append((int(lm.x * w), int(lm.y * h)))

            index_finger = lm_list[8]
            thumb = lm_list[4]

            distance = abs(index_finger[1] - thumb[1])

            # DRAW MODE
            if distance > 40:
                mode = "DRAW"
                if prev_x == 0 and prev_y == 0:
                    prev_x, prev_y = index_finger
                cv2.line(canvas, (prev_x, prev_y), index_finger, (0, 255, 0), 6)
                prev_x, prev_y = index_finger
            else:
                mode = "PAUSE"
                prev_x, prev_y = 0, 0

            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

    # ==============================
    # MERGE CANVAS
    # ==============================
    gray = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
    _, inv = cv2.threshold(gray, 50, 255, cv2.THRESH_BINARY_INV)
    inv = cv2.cvtColor(inv, cv2.COLOR_BGR2RGB)
    frame = cv2.bitwise_and(frame, inv)
    frame = cv2.bitwise_or(frame, canvas)

    # ==============================
    # FPS
    # ==============================
    c_time = time.time()
    fps = int(1 / (c_time - p_time)) if c_time != p_time else 0
    p_time = c_time

    cv2.putText(frame, f"Mode: {mode}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
    cv2.putText(frame, f"FPS: {fps}", (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
    cv2.putText(frame, "Q / ESC : Exit | C : Clear", (20, 120),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

    cv2.imshow("AI Hand Gesture Air Drawing", frame)

    # ==============================
    # EXIT & CONTROLS
    # ==============================
    key = cv2.waitKey(1) & 0xFF

    if key == ord('c'):
        canvas = np.zeros((720, 1280, 3), dtype=np.uint8)

    if key == ord('q') or key == 27:  # Q or ESC
        break

# ==============================
# CLEAN EXIT
# ==============================
cap.release()
cv2.destroyAllWindows()
