import cv2
import pickle

# Load trained model
model = cv2.face.LBPHFaceRecognizer_create()
model.read("face_model.xml")

# Load labels
with open("labels.pkl", "rb") as f:
    label_dict = pickle.load(f)

# Load face detector
face_classifier = cv2.CascadeClassifier(
    "C:/Users/A/OneDrive/Desktop/haarcascade_frontalface_default.xml"
)

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

print("Press ESC to exit")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Cannot access camera")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_classifier.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:

        face = gray[y:y+h, x:x+w]
        face = cv2.resize(face, (200, 200))

        label, confidence = model.predict(face)

        if confidence < 70:   # adjust 60-80 if needed
            name = label_dict[label]
        else:
            name = "Unknown"

        cv2.rectangle(frame, (x, y), (x+w, y+h), (0,255,0), 2)
        cv2.putText(frame, f"{name}", (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0,255,0), 2)

    cv2.imshow("Face Recognition", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()