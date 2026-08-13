import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.applications import MobileNetV2
from sklearn.metrics import confusion_matrix, classification_report
import numpy as np

DATA_DIR = "dataset"
IMG_SIZE = (224, 224)
BATCH_SIZE = 8   # smaller batch size since your dataset is small

train_ds = tf.keras.utils.image_dataset_from_directory(
    DATA_DIR, validation_split=0.1, subset="training",
    seed=42, image_size=IMG_SIZE, batch_size=BATCH_SIZE)

val_ds = tf.keras.utils.image_dataset_from_directory(
    DATA_DIR, validation_split=0.1, subset="validation",
    seed=42, image_size=IMG_SIZE, batch_size=BATCH_SIZE)

class_names = train_ds.class_names
print("Classes:", class_names)

augment = tf.keras.Sequential([
    layers.RandomFlip("horizontal"),
    layers.RandomRotation(0.15),
    layers.RandomZoom(0.15),
    layers.RandomContrast(0.1),
])

base_model = MobileNetV2(input_shape=IMG_SIZE + (3,), include_top=False, weights="imagenet")
base_model.trainable = False

model = models.Sequential([
    layers.Rescaling(1./255),
    augment,
    base_model,
    layers.GlobalAveragePooling2D(),
    layers.Dense(128, activation="relu"),
    layers.Dropout(0.3),
    layers.Dense(len(class_names), activation="softmax")
])

model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])

history = model.fit(train_ds, validation_data=val_ds, epochs=15)

y_true, y_pred = [], []
for images, labels in val_ds:
    preds = model.predict(images)
    y_true.extend(labels.numpy())
    y_pred.extend(np.argmax(preds, axis=1))

all_labels = list(range(len(class_names)))
print(confusion_matrix(y_true, y_pred, labels=all_labels))
print(classification_report(y_true, y_pred, labels=all_labels, target_names=class_names))

model.save("../models/crop_disease_model.keras")
with open("../models/class_names.txt", "w") as f:
    f.write("\n".join(class_names))

print("Model saved.")