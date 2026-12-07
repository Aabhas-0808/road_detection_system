# RoadScan - Road Damage Detection System
<img width="1600" height="900" alt="0b264dd4-fbaf-4483-9bdb-df397a08d895" src="https://github.com/user-attachments/assets/4714d668-9471-4017-8f55-9b0e4e47314e" />

A web app that detects road damage from images using AI. You upload a photo of a road and it highlights all the damaged areas automatically with bounding boxes and confidence scores.

---

## Features

- **Image Upload**: Users can upload any road image in JPG or PNG format.
- **AI Detection**: YOLOv8 scans the image and detects all damaged areas automatically.
- **Visual Output**: Results are shown with red bounding boxes and confidence scores on the image.
- **Download Result**: Users can download the annotated output image directly.

---

## Technologies Used

- **Flask**: A Python web framework used to build the backend.
- **YOLOv8 (Ultralytics)**: For object detection and damage identification.
- **OpenCV**: For drawing bounding boxes and processing the images.
- **HTML/CSS**: For designing the user interface.

---

## Getting Started

### Prerequisites

- Python 3.10 or 3.11
- pip

### Installation

1. Clone the repository:
```bash
git clone https://github.com/Aabhas-0808/road_detection_system.git
cd road_detection_system
```

2. Install the dependencies:
```bash
pip install -r requirements.txt
```

3. Run the app:
```bash
python app.py
```

4. Open your browser and go to `http://127.0.0.1:5000`
   

---

## Project Structure
road_detection_system/
├── app.py
├── requirements.txt
├── templates/
│   └── index.html
└── static/
├── uploads/
└── outputs/

Made by Aabhas
