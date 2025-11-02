# # # # prepare_dataset.py
# # # import os, shutil, random

# # # RAW_DIR = "dataset_raw"
# # # OUT_DIR = "dataset"
# # # TRAIN_RATIO = 0.7
# # # VAL_RATIO = 0.2
# # # TEST_RATIO = 0.1
# # # ALLOWED = {".jpg", ".jpeg", ".png", ".webp"}

# # # def is_image(f, folder):
# # #     ext = os.path.splitext(f.lower())[1]
# # #     if ext not in ALLOWED:
# # #         return False
# # #     full_path = os.path.join(folder, f)
# # #     if not os.path.isfile(full_path):
# # #         return False
# # #     if os.path.getsize(full_path) == 0:
# # #         print(f"Skipping empty file: {full_path}")
# # #         return False
# # #     return True

# # # def prepare():
# # #     if not os.path.exists(RAW_DIR):
# # #         print(f"Error: '{RAW_DIR}' not found. Create it and add class folders.")
# # #         return

# # #     for split in ("train", "val", "test"):
# # #         os.makedirs(os.path.join(OUT_DIR, split), exist_ok=True)

# # #     classes = [d for d in os.listdir(RAW_DIR) if os.path.isdir(os.path.join(RAW_DIR, d))]
# # #     if not classes:
# # #         print("No class folders found inside dataset_raw/")
# # #         return

# # #     random.seed(42)  # reproducible shuffle

# # #     for cls in classes:
# # #         src = os.path.join(RAW_DIR, cls)
# # #         imgs = [f for f in os.listdir(src) if is_image(f, src)]
# # #         imgs = [f for f in imgs if not f.startswith('.')]  # ignore hidden files
# # #         if not imgs:
# # #             print(f"No valid images in {src}, skipping.")
# # #             continue
# # #         random.shuffle(imgs)
# # #         n = len(imgs)
# # #         n_train = int(n * TRAIN_RATIO)
# # #         n_val = int(n * VAL_RATIO)

# # #         for i, img in enumerate(imgs):
# # #             if i < n_train:
# # #                 split = "train"
# # #             elif i < n_train + n_val:
# # #                 split = "val"
# # #             else:
# # #                 split = "test"
# # #             dst_dir = os.path.join(OUT_DIR, split, cls)
# # #             os.makedirs(dst_dir, exist_ok=True)
# # #             shutil.copy2(os.path.join(src, img), os.path.join(dst_dir, img))
# # #         print(f"Copied {n} images for class '{cls}' -> train/val/test.")
# # #     print("✅ Dataset prepared into 'dataset/' (train/val/test).")

# # # if __name__ == "__main__":
# # #     prepare()

# # # prepare_dataset.py
# # import os, shutil, random

# # RAW_DIR = "dataset_raw"
# # OUT_DIR = "dataset"
# # TRAIN_RATIO = 0.7
# # VAL_RATIO = 0.2
# # TEST_RATIO = 0.1
# # ALLOWED = {".jpg", ".jpeg", ".png", ".webp"}

# # def is_image(f):
# #     return os.path.splitext(f.lower())[1] in ALLOWED

# # def prepare():
# #     if not os.path.exists(RAW_DIR):
# #         print(f"Error: '{RAW_DIR}' not found.")
# #         return

# #     for split in ("train", "val", "test"):
# #         os.makedirs(os.path.join(OUT_DIR, split), exist_ok=True)

# #     classes = [d for d in os.listdir(RAW_DIR) if os.path.isdir(os.path.join(RAW_DIR, d))]
# #     for cls in classes:
# #         src = os.path.join(RAW_DIR, cls)
# #         imgs = [f for f in os.listdir(src) if is_image(f)]
# #         random.shuffle(imgs)
# #         n = len(imgs)
# #         n_train = int(n * TRAIN_RATIO)
# #         n_val = int(n * VAL_RATIO)
# #         for i, img in enumerate(imgs):
# #             if i < n_train: split = "train"
# #             elif i < n_train + n_val: split = "val"
# #             else: split = "test"
# #             dst_dir = os.path.join(OUT_DIR, split, cls)
# #             os.makedirs(dst_dir, exist_ok=True)
# #             shutil.copy2(os.path.join(src, img), os.path.join(dst_dir, img))
# #         print(f"Copied {n} images for class '{cls}' -> train/val/test.")
# #     print("✅ Dataset prepared into 'dataset/'")

# # if __name__ == "__main__":
# #     prepare()

# # prepare_dataset.py (robust version)
# import os
# import shutil
# import random
# from PIL import Image

# RAW_DIR = "dataset_raw"
# OUT_DIR = "dataset"
# TRAIN_RATIO = 0.7
# VAL_RATIO = 0.2
# TEST_RATIO = 0.1
# ALLOWED_EXT = {".jpg", ".jpeg", ".png", ".webp"}

# def is_image(file_path):
#     ext = os.path.splitext(file_path.lower())[1]
#     if ext not in ALLOWED_EXT:
#         return False
#     try:
#         with Image.open(file_path) as img:
#             img.verify()  # verify image is not corrupted
#         return True
#     except:
#         print(f"⚠️ Skipping corrupted image: {file_path}")
#         return False

# def prepare():
#     if not os.path.exists(RAW_DIR):
#         print(f"Error: '{RAW_DIR}' folder not found.")
#         return

#     for split in ("train", "val", "test"):
#         os.makedirs(os.path.join(OUT_DIR, split), exist_ok=True)

#     classes = [d for d in os.listdir(RAW_DIR) if os.path.isdir(os.path.join(RAW_DIR, d))]
#     if not classes:
#         print("No class folders found in dataset_raw/")
#         return

#     for cls in classes:
#         src_dir = os.path.join(RAW_DIR, cls)
#         images = [f for f in os.listdir(src_dir) if is_image(os.path.join(src_dir, f))]
#         if not images:
#             print(f"No valid images in {src_dir}, skipping.")
#             continue

#         random.shuffle(images)
#         n = len(images)
#         n_train = int(n * TRAIN_RATIO)
#         n_val = int(n * VAL_RATIO)

#         for i, img_name in enumerate(images):
#             if i < n_train:
#                 split = "train"
#             elif i < n_train + n_val:
#                 split = "val"
#             else:
#                 split = "test"
#             dst_dir = os.path.join(OUT_DIR, split, cls)
#             os.makedirs(dst_dir, exist_ok=True)
#             shutil.copy2(os.path.join(src_dir, img_name), os.path.join(dst_dir, img_name))

#         print(f"✅ Copied {len(images)} valid images for class '{cls}' -> train/val/test")

#     print("✅ Dataset preparation complete!")

# if __name__ == "__main__":
#     prepare()

import os
import shutil
from sklearn.model_selection import train_test_split
from tensorflow.keras.preprocessing.image import ImageDataGenerator, img_to_array, load_img # type: ignore

RAW_DIR = "dataset_raw"             # Original images
AUG_DIR = "augmented_dataset"   # Augmented images
FINAL_DIR = "prepared_dataset"  # Train/Val/Test output

os.makedirs(AUG_DIR, exist_ok=True)
os.makedirs(FINAL_DIR, exist_ok=True)

TARGET_COUNT = 40  # Desired images per class
IMG_EXTENSIONS = ('jpg','jpeg','png','webp')

datagen = ImageDataGenerator(
    rotation_range=40,
    zoom_range=0.3,
    width_shift_range=0.2,
    height_shift_range=0.2,
    shear_range=0.2,
    horizontal_flip=True,
    fill_mode='nearest'
)

for variety in os.listdir(RAW_DIR):
    input_path = os.path.join(RAW_DIR, variety)
    output_path = os.path.join(AUG_DIR, variety)
    os.makedirs(output_path, exist_ok=True)

    images = [img for img in os.listdir(input_path) if img.lower().endswith(IMG_EXTENSIONS)]
    count = len(images)
    print(f"{variety}: Found {count} images")

    for img_name in images:
        shutil.copy(os.path.join(input_path, img_name), os.path.join(output_path, img_name))

    if count < TARGET_COUNT:
        for img_name in images:
            img_path = os.path.join(input_path, img_name)
            img = load_img(img_path)
            x = img_to_array(img).reshape((1,) + img.size + (3,))
            i = 0
            for batch in datagen.flow(x, batch_size=1, save_to_dir=output_path,
                                      save_prefix='aug', save_format='jpg'):
                i += 1
                if i > (TARGET_COUNT - count) // len(images):
                    break
        print(f"{variety}: Augmented to ~{TARGET_COUNT} images")
    else:
        print(f"{variety}: Enough images, no augmentation needed")

# Split dataset
train_dir = os.path.join(FINAL_DIR, 'train')
val_dir = os.path.join(FINAL_DIR, 'val')
test_dir = os.path.join(FINAL_DIR, 'test')
for folder in [train_dir, val_dir, test_dir]:
    os.makedirs(folder, exist_ok=True)

for variety in os.listdir(AUG_DIR):
    variety_path = os.path.join(AUG_DIR, variety)
    images = [img for img in os.listdir(variety_path) if img.lower().endswith(IMG_EXTENSIONS)]

    train, temp = train_test_split(images, test_size=0.3, random_state=42)
    val, test = train_test_split(temp, test_size=0.33, random_state=42)

    for img_set, target_dir in [(train, train_dir), (val, val_dir), (test, test_dir)]:
        os.makedirs(os.path.join(target_dir, variety), exist_ok=True)
        for img in img_set:
            shutil.copy(os.path.join(variety_path, img), os.path.join(target_dir, variety, img))

print("✅ Dataset prepared successfully!")
