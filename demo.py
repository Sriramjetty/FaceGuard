import cv2
cam = cv2.VideoCapture(0)
detector = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
model = cv2.face.LBPHFaceRecognizer_create()
model.read("faces/owner.yml")
while True:
    ok, frame = cam.read()
    if not ok: break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    for x, y, w, h in detector.detectMultiScale(gray, 1.1, 5, minSize=(120, 120)):
        me = model.predict(cv2.resize(gray[y:y+h, x:x+w], (200, 200)))[1] < 70
        color = (0, 255, 0) if me else (0, 0, 255)
        cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
        cv2.putText(frame, "OWNER" if me else "STRANGER - would lock", (x, y-10), 0, 0.7, color, 2)
    cv2.imshow("FaceGuard demo - press q", frame)
    if cv2.waitKey(1) == ord("q"): break
cam.release()
cv2.destroyAllWindows()
