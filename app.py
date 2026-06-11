import os
import cv2
from flask import Flask, render_template, request, send_from_directory, flash
from ultralytics import YOLO

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_DIR = os.path.join(BASE_DIR, "templates")
UPLOAD_FOLDER = os.path.join("static", "uploads")
OUTPUT_FOLDER = os.path.join("static", "outputs")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

app = Flask(__name__, template_folder=TEMPLATE_DIR)
app.secret_key = 'secretkey'

model = YOLO("yolov8n.pt")

def detect_damage_yolo(image_path):
    results = model(image_path)[0]
    img = cv2.imread(image_path)

    if img is None:
        return None, 0

    count = 0
    for box in results.boxes:
        count += 1
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        cls = int(box.cls[0])
        conf = float(box.conf[0])
        label = f"{model.names[cls]} {conf:.0%}"
        cv2.rectangle(img, (x1, y1), (x2, y2), (0, 0, 255), 3)
        cv2.putText(img, label, (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2, cv2.LINE_AA)

    out_name = "output_" + os.path.basename(image_path)
    out_path = os.path.join(OUTPUT_FOLDER, out_name)
    cv2.imwrite(out_path, img)
    return out_name, count

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files.get("image")
        if not file or file.filename == "":
            flash("Please select an image to upload.")
            return render_template("index.html", uploaded=False)

        if not file.filename.lower().endswith(('.jpg', '.jpeg', '.png')):
            flash("Only .jpg, .jpeg, and .png files are supported.")
            return render_template("index.html", uploaded=False)

        img_path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(img_path)

        output_img, count = detect_damage_yolo(img_path)

        if output_img is None:
            flash("Could not read the image. Please try another file.")
            return render_template("index.html", uploaded=False)

        return render_template("index.html", uploaded=True, output_image=output_img, count=count)

    return render_template("index.html", uploaded=False)

@app.route("/download/<filename>")
def download(filename):
    return send_from_directory(OUTPUT_FOLDER, filename, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
