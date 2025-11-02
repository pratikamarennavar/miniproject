
# from flask import Flask, render_template, request, redirect, url_for
# import os
# import numpy as np
# from tensorflow.keras.models import load_model  # type: ignore
# from tensorflow.keras.preprocessing import image  # type: ignore
# from datetime import datetime

# app = Flask(__name__)

# # Folder for uploads
# UPLOAD_FOLDER = 'static/uploads'
# app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# # Load model
# MODEL_PATH = 'best_model.h5'
# model = load_model(MODEL_PATH)

# # Class labels
# CLASS_NAMES = ['asha', 'gulbarga', 'latur', 'nagpur', 'navapur']

# # Pigeon pea information
# VARIETY_INFO = {
#     "asha": {
#         "origin": "Developed by ICRISAT in India; known for its drought tolerance and high yield.",
#         "uses": "Used for dal, seed production, intercropping, and sustainable farming."
#     },
#     "gulbarga": {
#         "origin": "Widely grown in North Karnataka, India, especially around Gulbarga district.",
#         "uses": "High yielding; improves soil fertility and often used in mixed cropping systems."
#     },
#     "latur": {
#         "origin": "Cultivated mainly in Maharashtra; known for disease resistance.",
#         "uses": "Resistant to wilt; used both for food and animal fodder."
#     },
#     "nagpur": {
#         "origin": "Popular in central India, especially around Nagpur region.",
#         "uses": "Good cooking quality; preferred for high-quality tur dal production."
#     },
#     "navapur": {
#         "origin": "Native to Gujarat–Maharashtra border area; early-maturing variety.",
#         "uses": "Helps stabilize smallholder farming systems and suits short-season climates."
#     }
# }

# # ---------------- Home Page ---------------- #
# @app.route('/', methods=['GET', 'POST'])
# def index():
#     if request.method == 'POST':
#         if 'file' not in request.files:
#             return redirect(request.url)

#         file = request.files['file']
#         if file.filename == '':
#             return redirect(request.url)

#         if file:
#             filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
#             file.save(filepath)

#             # Image preprocessing
#             img = image.load_img(filepath, target_size=(224, 224))
#             img_array = image.img_to_array(img)
#             img_array = np.expand_dims(img_array, axis=0)
#             img_array /= 255.0

#             # Prediction
#             preds = model.predict(img_array)
#             class_index = np.argmax(preds[0])
#             label = CLASS_NAMES[class_index]
#             info = VARIETY_INFO.get(label, {"origin": "Unknown", "uses": "Unknown"})

#             # Save to history
#             with open("history.txt", "a") as f:
#                 f.write(f"{datetime.now()}, {label}, {file.filename}\n")

#             return render_template(
#                 'index.html',
#                 prediction=label.capitalize(),
#                 origin=info["origin"],
#                 uses=info["uses"],
#                 image_file=file.filename
#             )
#     return render_template('index.html')


# # ---------------- About Page ---------------- #
# @app.route('/about')
# def about():
#     return render_template('about.html', info=VARIETY_INFO)


# # ---------------- History Page ---------------- #
# @app.route('/history')
# def history():
#     history_items = []
#     if os.path.exists("history.txt"):
#         with open("history.txt", "r") as f:
#             for line in f.readlines():
#                 parts = line.strip().split(", ")
#                 if len(parts) == 3:
#                     history_items.append({
#                         "time": parts[0],
#                         "label": parts[1],
#                         "image": parts[2]
#                     })
#     return render_template('history.html', history=history_items)


# if __name__ == '__main__':
#     app.run(debug=True)

from flask import Flask, render_template, request, redirect
from werkzeug.utils import secure_filename
import os
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

# -----------------------------------
# Flask setup
# -----------------------------------
app = Flask(__name__)

UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Limit upload size (5 MB)
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024

# -----------------------------------
# Database Configuration (MySQL)
# -----------------------------------
DB_USER = 'root'
DB_PASS = 'Pratika%402005'  # encode @ as %40
DB_HOST = 'localhost'
DB_PORT = '3306'
DB_NAME = 'pigeon_pea_db'

app.config['SQLALCHEMY_DATABASE_URI'] = (
    f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database
db = SQLAlchemy(app)

# -----------------------------------
# Define Database Model
# -----------------------------------
class Prediction(db.Model):
    __tablename__ = 'predictions'
    id = db.Column(db.Integer, primary_key=True)
    image_name = db.Column(db.String(255), nullable=False)
    predicted_label = db.Column(db.String(100), nullable=False)
    confidence = db.Column(db.Float, nullable=False)
    timestamp = db.Column(db.String(80), nullable=False)


# Create DB tables if not exist
with app.app_context():
    db.create_all()

# -----------------------------------
# Load trained model
# -----------------------------------
MODEL_PATH = 'best_model.h5'
model = load_model(MODEL_PATH)

CLASS_NAMES = ['asha', 'gulbarga', 'latur', 'nagpur', 'navapur']

VARIETY_INFO = {
    "asha": {
        "origin": "Developed in India, known for drought tolerance.",
        "uses": "Used for dal, seed production, and sustainable farming."
    },
    "gulbarga": {
        "origin": "Grown widely in North Karnataka, India.",
        "uses": "High yielding; used in intercropping and soil improvement."
    },
    "latur": {
        "origin": "Cultivated mainly in Maharashtra.",
        "uses": "Resistant to wilt; used for food and fodder."
    },
    "nagpur": {
        "origin": "Popular in central India, around Nagpur region.",
        "uses": "Good cooking quality; widely consumed as tur dal."
    },
    "navapur": {
        "origin": "Native to Gujarat–Maharashtra border area.",
        "uses": "Early maturing; helps stabilize smallholder farming."
    }
}

# -----------------------------------
# Routes
# -----------------------------------
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        file = request.files.get('file')
        if not file or file.filename == '':
            return redirect(request.url)

        # Save uploaded file
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        # Preprocess image
        img = image.load_img(filepath, target_size=(224, 224))
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0) / 255.0

        # Predict
        preds = model.predict(img_array)
        class_index = np.argmax(preds[0])
        confidence = float(np.max(preds[0]) * 100.0)
        label = CLASS_NAMES[class_index]
        info = VARIETY_INFO.get(label, {"origin": "Unknown", "uses": "Unknown"})

        # Save prediction to DB
        new_pred = Prediction(
            image_name=filename,
            predicted_label=label,
            confidence=confidence,
            timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )
        db.session.add(new_pred)
        db.session.commit()

        return render_template(
            'index.html',
            prediction=label.capitalize(),
            confidence=f"{confidence:.2f}%",
            origin=info["origin"],
            uses=info["uses"],
            image_file=filename
        )

    return render_template('index.html')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/history')
def history():
    records = Prediction.query.order_by(Prediction.id.desc()).limit(50).all()
    return render_template('history.html', history=records)


# -----------------------------------
# Run Flask App
# -----------------------------------
if __name__ == '__main__':
    app.run(debug=True)
