
from ultralytics import YOLO
import os

# Load YOLOv8 pretrained model
model = YOLO("yolov8n.pt")

# Folder containing input images
image_folder = "images"

# Get all image files
image_files = [
    os.path.join(image_folder, file)
    for file in os.listdir(image_folder)
    if file.lower().endswith((".jpg", ".jpeg", ".png"))
]

print("Total images:", len(image_files))

# Detect objects in all images
results = model.predict(
    source=image_files,
    save=True
)

print("Detection completed for all images!")
