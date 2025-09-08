from flask import Flask, request, jsonify
from flask_cors import CORS
from models import Base, Case
from database import engine, SessionLocal
from ai_integration import process_image, prepare_dicom_image, prepare_image, load_model
from datetime import datetime
import config
import os

# --- Setup ---
app = Flask(__name__)
CORS(app)
app.config.from_object(config)

Base.metadata.create_all(bind=engine)
model = load_model()

@app.route("/")
def index():
    return "<h1>Real-Time Imaging Backend ✅</h1>"

# Upload + DB insert
@app.route("/upload", methods=["POST"])
def upload_file():
    db = SessionLocal()
    try:
        if "file" not in request.files:
            return jsonify({"error": "No file uploaded"}), 400
        file = request.files["file"]
        if file.filename == "":
            return jsonify({"error": "Empty filename"}), 400

        # Save file
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(filepath)

        # Run AI
        severity, thumb_path = process_image(filepath, model)

        case = Case(
            patient_id="patient123",  # demo
            patient_name=request.form.get("name", "Unknown"),
            patient_age=request.form.get("age", "N/A"),
            patient_sex=request.form.get("sex", "N/A"),
            severity_score=severity,
            timestamp=datetime.utcnow(),
            status="pending",
            thumbnail_path=thumb_path,
            file_name=file.filename
        )
        db.add(case)
        db.commit()
        db.refresh(case)

        # FIXED: return file name & severity so frontend can display
        return jsonify({
            "message": "File uploaded",
            "case_id": case.id,
            "file_name": case.file_name,
            "severity_score": round(case.severity_score, 4)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        db.close()

# Fetch all cases
@app.route("/cases", methods=["GET"])
def get_cases():
    db = SessionLocal()
    try:
        cases = db.query(Case).order_by(Case.severity_score.desc(), Case.timestamp.asc()).all()
        return jsonify([c.as_dict() for c in cases])
    finally:
        db.close()

# Direct predict endpoint
@app.route("/predict", methods=["POST"])
def predict():
    if model is None:
        return jsonify({"error": "Model not loaded"}), 500
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]
    if file.filename == "":
        return jsonify({"error": "No file selected"}), 400

    try:
        filename = file.filename
        file_bytes = file.read()

        if filename.lower().endswith(".dcm"):
            processed = prepare_dicom_image(file_bytes)
        else:
            processed = prepare_image(file_bytes)

        prediction = model.predict(processed)
        severity = float(prediction[0][0])

        return jsonify({"severity_score": round(severity, 4), "file_name": filename})

    except Exception as e:
        return jsonify({"error": f"Processing failed: {str(e)}"}), 500

if __name__ == "__main__":
    app.run(debug=app.config["DEBUG"], port=5000)