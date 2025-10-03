import cv2
import mediapipe as mp
import pyautogui

# Open webcam
cap = cv2.VideoCapture(0)

# Mediapipe hands setup
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)  # Detect 1 hand for simplicity
mp_draw = mp.solutions.drawing_utils

# Main loop
while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(frame_rgb)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            # Finger positions
            index_up = hand_landmarks.landmark[8].y < hand_landmarks.landmark[6].y
            middle_up = hand_landmarks.landmark[12].y < hand_landmarks.landmark[10].y
            ring_up = hand_landmarks.landmark[16].y < hand_landmarks.landmark[14].y
            pinky_up = hand_landmarks.landmark[20].y < hand_landmarks.landmark[18].y
            thumb_up = hand_landmarks.landmark[4].x < hand_landmarks.landmark[3].x  # simple left/right detection

            # Gestures → Actions
            if index_up and not middle_up and not ring_up:  # Only index up
                pyautogui.press("up")
                print("UP pressed")
            elif index_up and middle_up and not ring_up:  # Index + middle
                pyautogui.press("down")
                print("DOWN pressed")
            elif thumb_up and not index_up:  # Only thumb
                pyautogui.press("left")
                print("LEFT pressed")
            elif index_up and ring_up and not middle_up:  # Index + ring
                pyautogui.press("right")
                print("RIGHT pressed")
            elif index_up and middle_up and ring_up and not pinky_up:  # Three fingers
                pyautogui.press("space")
                print("SPACE pressed")
            elif pinky_up:  # Pinky → left click
                pyautogui.click()
                print("Mouse Clicked")

    # Show webcam
    cv2.imshow("Hand Gesture Game Controller", frame)

    # ESC to exit
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
