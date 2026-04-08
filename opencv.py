import cv2
import os

# Load face classifier
face_classifier = cv2.CascadeClassifier(
    "C:/Users/A/OneDrive/Desktop/haarcascade_frontalface_default.xml"
)

# Start webcam
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

# Ask for person name
person_name = input("Enter person name: ")

# Dataset folder
base_dataset_path = "C:/Users/A/OneDrive/Desktop/dataset"
dataset_path = os.path.join(base_dataset_path, person_name)
os.makedirs(dataset_path, exist_ok=True)
print(f"📁 Dataset folder: {dataset_path}")

count = 0  # image counter

# Function to detect and crop face
def face_extractor(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_classifier.detectMultiScale(gray, 1.3, 5)
    if len(faces) == 0:
        return None
    for (x, y, w, h) in faces:
        return img[y:y+h, x:x+w]

print("Press ESC to stop capturing. Move your head for different angles!")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Cannot access webcam")
        break

    # Show live webcam feed
    cv2.imshow("Webcam Feed", frame)

    # Detect face
    face = face_extractor(frame)
    if face is not None:
        face_resized = cv2.resize(face, (200, 200))
        face_gray = cv2.cvtColor(face_resized, cv2.COLOR_BGR2GRAY)
        cv2.imshow("Face Cropper", face_gray)

        # Increment counter and save image
        count += 1
        file_path = os.path.join(dataset_path, f"{count}.jpg")
        cv2.imwrite(file_path, face_gray)
        print(f"Saved image {count}")

    key = cv2.waitKey(100) & 0xFF
    if key == 27 or count >= 100:  # ESC or 100 images
        break

cap.release()
cv2.destroyAllWindows()
print(f"✅ Dataset collected for {person_name} ({count} images)")
