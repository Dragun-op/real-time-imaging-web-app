from flask import Flask, request, jsonify
from flask_cors import CORS
from models import Base, Case
from database import engine, SessionLocal
from ai_integration import process_image
from datetime import datetime
import config
import os

app = Flask(__name__)
CORS(app)
app.config.from_object(config)

# Initialize DB
Base.metadata.create_all(bind=engine)

@app.route("/")
def index():
    return "<h1>hello shawty</h1>"



@app.route("/upload", methods=["POST"])
def upload_file():
    db = SessionLocal()
    try:
        if "file" not in request.files:
            return jsonify({"error": "No file uploaded"}), 400

        file = request.files["file"]
        if file.filename == "":
            return jsonify({"error": "Empty filename"}), 400

        filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(filepath)

        severity, thumb_path = process_image(filepath)

        case = Case(
            patient_id="patient123",
            severity_score=severity,
            timestamp=datetime.utcnow(),
            status="pending",
            thumbnail_path=thumb_path,
        )
        db.add(case)
        db.commit()
        db.refresh(case)

        return jsonify({"message": "File uploaded", "case_id": case.id})

    finally:
        db.close()


@app.route("/cases", methods=["GET"])
def get_cases():
    db = SessionLocal()
    try:
        cases = (
            db.query(Case)
            .order_by(Case.severity_score.desc(), Case.timestamp.asc())
            .all()
        )
        return jsonify([c.as_dict() for c in cases])
    finally:
        db.close()


if __name__ == "__main__":
    app.run(debug=app.config["DEBUG"],port=8080)
