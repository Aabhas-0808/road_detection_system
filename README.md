#RoadScan - Road Damage Detection System
A web app that detects road damage from images using AI. You just upload a photo of a road and it highlights all the damaged areas automatically with bounding boxes.
Built this as a computer vision project to learn how object detection works in real world scenarios.

What it does

Upload any road image in JPG or PNG format
YOLOv8 scans the image and detects damaged areas
Shows the result with bounding boxes and confidence scores
You can download the output image directly


Tech Stack

Python
Flask
YOLOv8 (Ultralytics)
OpenCV
HTML and CSS


How to run it locally
Clone the repo:
bashgit clone https://github.com/Aabhas-0808/road-damage-detection.git
cd road-damage-detection
Install the dependencies:
bashpip install -r requirements.txt
Run the app:
bashpython app.py
Then open your browser and go to http://127.0.0.1:5000

Project Structure
road_detection_system/
├── app.py
├── requirements.txt
├── templates/
│   └── index.html
└── static/
    ├── uploads/
    └── outputs/

Requirements
Make sure you have these installed:

Python 3.10 or 3.11
pip

All other dependencies are in requirements.txt

Made by Aabhas
