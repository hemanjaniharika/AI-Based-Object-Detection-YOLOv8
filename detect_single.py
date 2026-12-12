
from ultralytics import YOLO

# Load pretrained YOLOv8 model
model = YOLO("yolov8n.pt")

# Give your image path here
image_path = "images/image4.jpg"

# Detect objects
results = model.predict(
    source=image_path,
    show=True,
    save=True
)

print("Detection completed!")
