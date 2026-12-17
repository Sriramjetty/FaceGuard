import cv2, os, numpy as np

os.makedirs("faces", exist_ok=True)
cam = cv2.VideoCapture(0)
detector = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
photos = []

while len(photos) < 50:
    ok, frame = cam.read()
    if not ok: break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    found = detector.detectMultiScale(gray, 1.1, 5, minSize=(120, 120))
    if len(found) == 1:
        x, y, w, h = found[0]
        photos.append(cv2.resize(gray[y:y+h, x:x+w], (200, 200)))
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
    cv2.imshow("Enrolling - turn your head slowly", frame)
    if cv2.waitKey(200) == ord("q"): break

cam.release()
cv2.destroyAllWindows()
if len(photos) == 50:
    model = cv2.face.LBPHFaceRecognizer_create()
    model.train(photos, np.zeros(50, dtype=np.int32))
    model.write("faces/owner.yml")
    print("Enrolled")
else:
    print("Not enough photos, try again")