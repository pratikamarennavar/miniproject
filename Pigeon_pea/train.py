
# # import os, json
# # import tensorflow as tf
# # from tensorflow.keras.preprocessing import image_dataset_from_directory
# # from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau

# # TRAIN_DIR = "dataset/train"
# # VAL_DIR = "dataset/val"
# # MODEL_DIR = "model"
# # IMG_SIZE  = (224, 224)
# # BATCH_SIZE = 8
# # EPOCHS_FREEZE = 15
# # EPOCHS_FINETUNE = 25
# # os.makedirs(MODEL_DIR, exist_ok=True)

# # AUTOTUNE = tf.data.AUTOTUNE

# # def get_datasets():
# #     train_ds = image_dataset_from_directory(TRAIN_DIR, image_size=IMG_SIZE, batch_size=BATCH_SIZE, shuffle=True)
# #     val_ds = image_dataset_from_directory(VAL_DIR, image_size=IMG_SIZE, batch_size=BATCH_SIZE)
# #     print("Class names:", train_ds.class_names)
# #     return train_ds, val_ds, train_ds.class_names

# # data_augmentation = tf.keras.Sequential([
# #     tf.keras.layers.RandomFlip("horizontal"),
# #     tf.keras.layers.RandomRotation(0.3),
# #     tf.keras.layers.RandomZoom(0.2),
# #     tf.keras.layers.RandomContrast(0.2),
# #     tf.keras.layers.RandomTranslation(0.1,0.1),
# # ])

# # def build_model(num_classes):
# #     base_model = tf.keras.applications.MobileNetV2(input_shape=IMG_SIZE+(3,), include_top=False, weights="imagenet")
# #     base_model.trainable = False
# #     inputs = tf.keras.Input(shape=IMG_SIZE+(3,))
# #     x = data_augmentation(inputs)
# #     x = tf.keras.applications.mobilenet_v2.preprocess_input(x)
# #     x = base_model(x, training=False)
# #     x = tf.keras.layers.GlobalAveragePooling2D()(x)
# #     x = tf.keras.layers.Dropout(0.3)(x)
# #     outputs = tf.keras.layers.Dense(num_classes, activation="softmax")(x)
# #     return tf.keras.Model(inputs, outputs), base_model

# # def main():
# #     train_ds, val_ds, class_names = get_datasets()
# #     with open(os.path.join(MODEL_DIR, "classes.json"), "w") as f:
# #         json.dump(class_names, f, indent=2)

# #     normalization = tf.keras.layers.Rescaling(1./255)
# #     train_ds = train_ds.map(lambda x,y: (normalization(x), y)).cache().prefetch(AUTOTUNE)
# #     val_ds = val_ds.map(lambda x,y: (normalization(x), y)).cache().prefetch(AUTOTUNE)

# #     model, base_model = build_model(len(class_names))
# #     model.compile(optimizer=tf.keras.optimizers.Adam(1e-3), loss="sparse_categorical_crossentropy", metrics=["accuracy"])

# #     callbacks = [
# #         EarlyStopping(monitor="val_accuracy", patience=8, restore_best_weights=True),
# #         ReduceLROnPlateau(monitor="val_loss", factor=0.5, patience=5, min_lr=1e-6)
# #     ]

# #     print("=== Training head ===")
# #     model.fit(train_ds, validation_data=val_ds, epochs=EPOCHS_FREEZE, callbacks=callbacks)

# #     print("=== Fine-tuning base model ===")
# #     base_model.trainable = True
# #     fine_tune_at = int(len(base_model.layers) * 0.5)
# #     for layer in base_model.layers[:fine_tune_at]:
# #         layer.trainable = False

# #     model.compile(optimizer=tf.keras.optimizers.Adam(1e-5), loss="sparse_categorical_crossentropy", metrics=["accuracy"])
# #     model.fit(train_ds, validation_data=val_ds, epochs=EPOCHS_FREEZE+EPOCHS_FINETUNE, initial_epoch=EPOCHS_FREEZE, callbacks=callbacks)

# #     model.save(os.path.join(MODEL_DIR, "pigeon_pea_model"))
# #     print("✅ Model saved!")

# # if __name__ == "__main__":
# #     main()

# # train.py (correct, warning-free)
# import os
# import json
# import tensorflow as tf
# from tensorflow.keras.utils import image_dataset_from_directory # type: ignore
# from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau # type: ignore

# # -----------------------
# # Config
# # -----------------------
# TRAIN_DIR = "dataset/train"
# VAL_DIR   = "dataset/val"
# MODEL_DIR = "model"
# IMG_SIZE  = (224, 224)
# BATCH_SIZE = 8
# EPOCHS_FREEZE = 15
# EPOCHS_FINETUNE = 25
# os.makedirs(MODEL_DIR, exist_ok=True)

# AUTOTUNE = tf.data.AUTOTUNE

# # -----------------------
# # Dataset
# # -----------------------
# def get_datasets():
#     train_ds = image_dataset_from_directory(
#         TRAIN_DIR,
#         image_size=IMG_SIZE,
#         batch_size=BATCH_SIZE,
#         shuffle=True
#     )
#     val_ds = image_dataset_from_directory(
#         VAL_DIR,
#         image_size=IMG_SIZE,
#         batch_size=BATCH_SIZE
#     )
#     print("Class names:", train_ds.class_names)
#     return train_ds, val_ds, train_ds.class_names

# # -----------------------
# # Data Augmentation
# # -----------------------
# data_augmentation = tf.keras.Sequential([
#     tf.keras.layers.RandomFlip("horizontal"),
#     tf.keras.layers.RandomRotation(0.3),
#     tf.keras.layers.RandomZoom(0.2),
#     tf.keras.layers.RandomContrast(0.2),
#     tf.keras.layers.RandomTranslation(0.1, 0.1),
# ])

# # -----------------------
# # Build Model
# # -----------------------
# def build_model(num_classes):
#     base_model = tf.keras.applications.MobileNetV2(
#         input_shape=IMG_SIZE + (3,),
#         include_top=False,
#         weights="imagenet"
#     )
#     base_model.trainable = False

#     inputs = tf.keras.Input(shape=IMG_SIZE + (3,))
#     x = data_augmentation(inputs)
#     x = tf.keras.applications.mobilenet_v2.preprocess_input(x)
#     x = base_model(x, training=False)
#     x = tf.keras.layers.GlobalAveragePooling2D()(x)
#     x = tf.keras.layers.Dropout(0.3)(x)
#     outputs = tf.keras.layers.Dense(num_classes, activation="softmax")(x)
#     model = tf.keras.Model(inputs, outputs)
#     return model, base_model

# # -----------------------
# # Main Training
# # -----------------------
# def main():
#     train_ds, val_ds, class_names = get_datasets()

#     # Save class names
#     with open(os.path.join(MODEL_DIR, "classes.json"), "w") as f:
#         json.dump(class_names, f, indent=2)

#     # Normalize datasets
#     normalization = tf.keras.layers.Rescaling(1./255)
#     train_ds = train_ds.map(lambda x, y: (normalization(x), y)).cache().prefetch(AUTOTUNE)
#     val_ds = val_ds.map(lambda x, y: (normalization(x), y)).cache().prefetch(AUTOTUNE)

#     # Build model
#     model, base_model = build_model(len(class_names))
#     model.compile(
#         optimizer=tf.keras.optimizers.Adam(1e-3),
#         loss="sparse_categorical_crossentropy",
#         metrics=["accuracy"]
#     )

#     # Callbacks
#     callbacks = [
#         EarlyStopping(monitor="val_accuracy", patience=8, restore_best_weights=True),
#         ReduceLROnPlateau(monitor="val_loss", factor=0.5, patience=5, min_lr=1e-6)
#     ]

#     print("=== Training head (base frozen) ===")
#     model.fit(
#         train_ds,
#         validation_data=val_ds,
#         epochs=EPOCHS_FREEZE,
#         callbacks=callbacks
#     )

#     print("=== Fine-tuning base model ===")
#     base_model.trainable = True
#     fine_tune_at = int(len(base_model.layers) * 0.5)
#     for layer in base_model.layers[:fine_tune_at]:
#         layer.trainable = False

#     model.compile(
#         optimizer=tf.keras.optimizers.Adam(1e-5),
#         loss="sparse_categorical_crossentropy",
#         metrics=["accuracy"]
#     )
#     model.fit(
#         train_ds,
#         validation_data=val_ds,
#         epochs=EPOCHS_FREEZE + EPOCHS_FINETUNE,
#         initial_epoch=EPOCHS_FREEZE,
#         callbacks=callbacks
#     )

#     # Save model
#     model.save(os.path.join(MODEL_DIR, "pigeon_pea_model"))
#     print("✅ Model saved successfully!")

# if __name__ == "__main__":
#     main()
# train.py
# --------------------------------------------
# Pigeon Pea Variety Classification (MobileNetV2)
# --------------------------------------------

import os
import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau, ModelCheckpoint
from sklearn.utils import class_weight
import matplotlib.pyplot as plt

# --------------------------
# 1. Folder Setup
# --------------------------
BASE_DIR = "prepared_dataset"  # created by prepare_dataset.py
TRAIN_DIR = os.path.join(BASE_DIR, "train")
VAL_DIR = os.path.join(BASE_DIR, "val")
TEST_DIR = os.path.join(BASE_DIR, "test")

# --------------------------
# 2. Image Parameters
# --------------------------
IMG_SIZE = (224, 224)
BATCH_SIZE = 16
EPOCHS = 25
LEARNING_RATE = 0.0001

# --------------------------
# 3. Data Generators
# --------------------------
train_datagen = ImageDataGenerator(rescale=1./255)
val_datagen = ImageDataGenerator(rescale=1./255)

train_data = train_datagen.flow_from_directory(
    TRAIN_DIR,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='categorical'
)

val_data = val_datagen.flow_from_directory(
    VAL_DIR,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='categorical'
)

print("Classes:", train_data.class_indices)

# --------------------------
# 4. Class Weights (Fix for sklearn >= 1.3)
# --------------------------
class_weights_array = class_weight.compute_class_weight(
    class_weight='balanced',
    classes=np.unique(train_data.classes),
    y=train_data.classes
)
class_weights = dict(enumerate(class_weights_array))
print("✅ Class Weights:", class_weights)

# --------------------------
# 5. Model Setup (MobileNetV2)
# --------------------------
base_model = MobileNetV2(weights='imagenet', include_top=False, input_shape=(224, 224, 3))
base_model.trainable = False  # Freeze base layers

model = Sequential([
    base_model,
    GlobalAveragePooling2D(),
    Dropout(0.3),
    Dense(128, activation='relu'),
    Dropout(0.2),
    Dense(train_data.num_classes, activation='softmax')
])

# --------------------------
# 6. Compile Model
# --------------------------
model.compile(
    optimizer=Adam(learning_rate=LEARNING_RATE),
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

# --------------------------
# 7. Callbacks
# --------------------------
early_stop = EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True)
reduce_lr = ReduceLROnPlateau(monitor='val_loss', factor=0.2, patience=3, min_lr=1e-6)
checkpoint = ModelCheckpoint("best_model.h5", monitor='val_accuracy', save_best_only=True, verbose=1)

# --------------------------
# 8. Train Model
# --------------------------
history = model.fit(
    train_data,
    validation_data=val_data,
    epochs=EPOCHS,
    class_weight=class_weights,
    callbacks=[early_stop, reduce_lr, checkpoint]
)

# --------------------------
# 9. Evaluate on Test Data
# --------------------------
test_datagen = ImageDataGenerator(rescale=1./255)
test_data = test_datagen.flow_from_directory(
    TEST_DIR,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    shuffle=False
)

loss, acc = model.evaluate(test_data)
print(f"✅ Test Accuracy: {acc*100:.2f}% | Test Loss: {loss:.4f}")

# --------------------------
# 10. Save Final Model
# --------------------------
model.save("pigeon_pea_model.h5")
model.save("pigeon_pea_saved_model")

print("🎉 Model training complete and saved successfully!")

# --------------------------
# 11. Plot Training Graphs
# --------------------------
plt.figure(figsize=(8,4))
plt.plot(history.history['accuracy'], label='Train Acc')
plt.plot(history.history['val_accuracy'], label='Val Acc')
plt.title("Model Accuracy")
plt.xlabel("Epoch")
plt.ylabel("Accuracy")
plt.legend()
plt.show()

plt.figure(figsize=(8,4))
plt.plot(history.history['loss'], label='Train Loss')
plt.plot(history.history['val_loss'], label='Val Loss')
plt.title("Model Loss")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.legend()
plt.show()
