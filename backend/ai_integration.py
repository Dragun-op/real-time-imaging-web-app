import os
import config
import tensorflow as tf
from PIL import Image
import numpy as np
import pydicom
import io

# --- Load model ---
def load_model():
    MODEL_PATH = r"B:/vs code programs/real-time-imaging/backend/ai_model/resnet50_anomaly_detector.h5"
    try:
        model = tf.keras.models.load_model(MODEL_PATH)
        print(f"✅ Model loaded from {MODEL_PATH}")
        return model
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        return None

# --- Inference Processor ---
def process_image(filepath, model):
    """Run AI inference and generate thumbnail."""
    with open(filepath, "rb") as f:
        file_bytes = f.read()

    if filepath.lower().endswith(".dcm"):
        processed = prepare_dicom_image(file_bytes)
    else:
        processed = prepare_image(file_bytes)

    prediction = model.predict(processed)
    severity = float(prediction[0][0])

    # Save thumbnail
    filename = os.path.basename(filepath) + ".png"
    thumb_path = os.path.join(config.THUMBNAIL_FOLDER, filename)
    img = Image.open(io.BytesIO(file_bytes)).convert("RGB")
    img.thumbnail((128, 128))
    img.save(thumb_path)

    return severity, thumb_path

# --- Preprocessing for normal images ---
def prepare_image(image_bytes):
    img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    img = img.resize((224, 224))
    img_array = tf.keras.preprocessing.image.img_to_array(img)
    img_array_expanded = np.expand_dims(img_array, axis=0)
    return tf.keras.applications.resnet50.preprocess_input(img_array_expanded)

# --- Preprocessing for DICOM ---
def prepare_dicom_image(image_bytes):
    dicom_file = pydicom.dcmread(io.BytesIO(image_bytes))
    pixel_array = dicom_file.pixel_array
    pixel_array = pixel_array.astype(float)
    pixel_array = (np.maximum(pixel_array, 0) / pixel_array.max()) * 255.0
    pixel_array = np.uint8(pixel_array)
    img = Image.fromarray(pixel_array).convert("RGB")
    img = img.resize((224, 224))
    img_array = tf.keras.preprocessing.image.img_to_array(img)
    img_array_expanded = np.expand_dims(img_array, axis=0)
    return tf.keras.applications.resnet50.preprocess_input(img_array_expanded)
