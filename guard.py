import cv2, time, ctypes

cam = cv2.VideoCapture(0)
detector = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
model = cv2.face.LBPHFaceRecognizer_create()
model.read("faces/owner.yml")
last_owner = time.time()
armed = True

while True:
    ok, frame = cam.read()
    if ok:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        found = detector.detectMultiScale(gray, 1.1, 5, minSize=(120, 120))
        for x, y, w, h in found:
            score = model.predict(cv2.resize(gray[y:y+h, x:x+w], (200, 200)))[1]
            print("score:", round(score))
            if score < 70:
                last_owner = time.time()
                armed = True
        limit = 5 if len(found) else 30
        if armed and time.time() - last_owner > limit:
            ctypes.windll.user32.LockWorkStation()
            armed = False
    time.sleep(1)
