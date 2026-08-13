import tensorflow as tf
import numpy as np
from PIL import Image
import io
import os

MODEL_PATH = os.path.join("..", "models", "crop_disease_model.keras")
CLASS_NAMES_PATH = os.path.join("..", "models", "class_names.txt")

model = tf.keras.models.load_model(MODEL_PATH)

with open(CLASS_NAMES_PATH) as f:
    class_names = f.read().splitlines()

def predict_disease(image_bytes: bytes):
    img = Image.open(io.BytesIO(image_bytes)).convert("RGB").resize((224, 224))
    arr = np.expand_dims(np.array(img), axis=0)

    predictions = model.predict(arr)
    predicted_index = int(np.argmax(predictions[0]))
    confidence = float(predictions[0][predicted_index])

    return class_names[predicted_index], confidence