import cv2
import mediapipe as mp
import pyautogui
import time

cap = cv2.VideoCapture(0)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(frame_rgb)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            index_up = hand_landmarks.landmark[8].y < hand_landmarks.landmark[6].y
            middle_up = hand_landmarks.landmark[12].y < hand_landmarks.landmark[10].y
            ring_up = hand_landmarks.landmark[16].y < hand_landmarks.landmark[14].y
            pinky_up = hand_landmarks.landmark[20].y < hand_landmarks.landmark[18].y
            thumb_left = hand_landmarks.landmark[4].x < hand_landmarks.landmark[3].x - 0.02
            thumb_right = hand_landmarks.landmark[4].x > hand_landmarks.landmark[3].x + 0.02

            # Jump
            if index_up and not middle_up and not ring_up:
                pyautogui.keyDown("up")
                time.sleep(0.1)
                pyautogui.keyUp("up")
                print("UP pressed")
            # Roll
            elif middle_up and not index_up:
                pyautogui.keyDown("down")
                time.sleep(0.1)
                pyautogui.keyUp("down")
                print("DOWN pressed")
            # Move Left
            elif thumb_left:
                pyautogui.keyDown("left")
                time.sleep(0.1)
                pyautogui.keyUp("left")
                print("LEFT pressed")
            # Move Right
            elif thumb_right:
                pyautogui.keyDown("right")
                time.sleep(0.1)
                pyautogui.keyUp("right")
                print("RIGHT pressed")
            # Click
            elif pinky_up:
                pyautogui.click()
                print("Mouse Clicked")

    cv2.imshow("Hand Gesture Game Controller", frame)
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
