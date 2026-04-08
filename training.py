import cv2
import os
import numpy as np
import pickle

dataset_path = "C:/Users/A/OneDrive/Desktop/dataset"

faces = []
labels = []
label_dict = {}

current_label = 0

for person_name in os.listdir(dataset_path):
    person_path = os.path.join(dataset_path, person_name)

    if not os.path.isdir(person_path):
        continue

    label_dict[current_label] = person_name
    print(f"Loading images for: {person_name}")

    # Walk through subfolders and files
    for root, dirs, files in os.walk(person_path):
        for file in files:

            if not file.lower().endswith(('.jpg', '.jpeg', '.png')):
                continue

            image_path = os.path.join(root, file)

            img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
            if img is None:
                print("Skipped:", image_path)
                continue

            img = cv2.resize(img, (200, 200))

            faces.append(img)
            labels.append(current_label)

    current_label += 1

faces = np.array(faces)
labels = np.array(labels)

if len(faces) == 0:
    print("❌ No training images found. Check your dataset folder.")
    exit()

model = cv2.face.LBPHFaceRecognizer_create()
model.train(faces, labels)

model.save("face_model.xml")

with open("labels.pkl", "wb") as f:
    pickle.dump(label_dict, f)

print("✅ Training completed successfully!")
print("Labels:", label_dict)