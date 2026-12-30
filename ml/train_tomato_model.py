"""Train the tomato disease model (MobileNetV2 transfer learning).

Run this in Google Colab (free GPU) or on a PC:
    python train_tomato_model.py  path/to/tomato_images
The folder must contain ONE sub-folder per class, for example:
    tomato_images/Tomato___healthy/ ...jpg
    tomato_images/Tomato___Early_blight/ ...jpg
(PlantVillage tomato folders already look like this.)
It creates tomato_model.keras and labels.json -> copy both into the project's models/ folder.
"""
import json
import sys

import tensorflow as tf

data_dir = sys.argv[1]
SIZE, BATCH = (224, 224), 32

train = tf.keras.utils.image_dataset_from_directory(
    data_dir, validation_split=0.2, subset="training", seed=42, image_size=SIZE, batch_size=BATCH)
val = tf.keras.utils.image_dataset_from_directory(
    data_dir, validation_split=0.2, subset="validation", seed=42, image_size=SIZE, batch_size=BATCH)
class_names = train.class_names
print("Classes:", class_names)

augment = tf.keras.Sequential([
    tf.keras.layers.RandomFlip("horizontal_and_vertical"),
    tf.keras.layers.RandomRotation(0.2),
    tf.keras.layers.RandomZoom(0.2),
])
base = tf.keras.applications.MobileNetV2(input_shape=SIZE + (3,), include_top=False, weights="imagenet")
base.trainable = False                                   # keep the pretrained knowledge

inputs = tf.keras.Input(shape=SIZE + (3,))               # raw pixels 0-255
x = augment(inputs)
x = tf.keras.layers.Rescaling(1 / 127.5, offset=-1)(x)   # MobileNetV2 expects -1 to 1
x = base(x, training=False)
x = tf.keras.layers.GlobalAveragePooling2D()(x)
x = tf.keras.layers.Dropout(0.2)(x)
outputs = tf.keras.layers.Dense(len(class_names), activation="softmax")(x)
model = tf.keras.Model(inputs, outputs)

model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
model.fit(train, validation_data=val, epochs=5)
print("Validation accuracy:", model.evaluate(val)[1])

model.save("tomato_model.keras")
json.dump(class_names, open("labels.json", "w"))
print("Saved tomato_model.keras and labels.json")
