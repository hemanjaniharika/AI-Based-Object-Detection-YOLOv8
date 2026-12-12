# AI-Based Object Detection Using YOLOv8

## Project Overview

This project implements object detection using the YOLOv8 (You Only Look Once) pretrained model. It identifies and locates multiple objects in images using bounding boxes and labels.

The project supports batch processing, allowing multiple images to be analyzed in a single execution.

## Features

- Detects multiple objects in images.
- Supports individual image detection.
- Supports batch processing of multiple images.
- Displays object labels and bounding boxes.
- Saves annotated images automatically.
- Uses the lightweight YOLOv8 Nano model.

## Technologies Used

- Python
- YOLOv8
- Ultralytics
- OpenCV

## Project Structure

OBJECTDETECTION/
├── detect.py
├── detect_single.py
├── bus.jpg
├── requirements.txt
├── README.md
├── .gitignore
└── images/

## Installation and Execution
Run the following command:

```bash
python detect_single.py
### 1. Clone the repository

```bash
git clone https://github.com/hemanjaniharika/AI-Based-Object-Detection-YOLOv8.git
cd AI-Based-Object-Detection-YOLOv8
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Add input images

Place your `.jpg`, `.jpeg`, or `.png` images inside the `images` folder.

### 4. Run the project

```bash
python detect.py
```

## Output

The model detects objects in the input images and saves the annotated results in the `runs/detect/` directory.

## Model Information

- **Framework:** Ultralytics
- **Model:** YOLOv8 Nano (`yolov8n.pt`)
- **Approach:** Python-based batch image detection using a pretrained model.


