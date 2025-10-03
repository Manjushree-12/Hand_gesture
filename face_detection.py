import cv2

# ===== 1. Phone IP Webcam URL =====
url = "http://192.0.0.4:8080/video"  # Replace with your phone IP

# ===== 2. Load Haar cascade for face detection =====
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

# ===== 3. Open video stream =====
cap = cv2.VideoCapture(url)
if not cap.isOpened():
    print("Cannot open camera stream. Check your IP!")
    exit()

# ===== 4. Main loop =====
while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # ===== 5. Detect faces =====
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)

    # ===== 6. Draw rectangles around faces =====
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    # ===== 7. Display =====
    cv2.imshow("Face Detection", frame)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# ===== 8. Release resources =====
cap.release()
cv2.destroyAllWindows()
