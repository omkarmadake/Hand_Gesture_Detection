# ✋ Hand Gesture Recognition System

This project uses your webcam to recognize custom hand gestures (like 👌, 👊, etc.) using **MediaPipe** for landmark detection and **RandomForestClassifier** from scikit-learn for classification.

---

## 📌 Features

- Real-time hand gesture detection via webcam.
- Collect your own gesture images.
- Train a classifier on your dataset.
- Predict gestures in real-time with on-screen display.

---

## 🛠️ Tech Stack

- **Python 3.7+**
- **OpenCV**
- **MediaPipe**
- **Scikit-learn**
- **NumPy**

---

## 📁 Folder Structure

```
project_folder/
├── collectimages.py           # Collect gesture images from webcam
├── createdtaset.py            # Create dataset using MediaPipe landmarks
├── trainclassifier.py         # Train Random Forest classifier
├── inferenceclassifier.py     # Run real-time prediction using webcam
├── data/                      # Folder to store class-wise gesture images
│   ├── 0/                     # Class 0 images (e.g., ok👍)
│   ├── 1/                     # Class 1 images (e.g., fuck)
│   └── 2/                     # Class 2 images (e.g., fist👊)
├── data.pickle                # Serialized dataset with features and labels
└── model.p                    # Trained classifier model
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/your-username/gesture-classifier.git
cd gesture-classifier
```

### 2. Set up virtual environment (optional but recommended)

```bash
python -m venv venv
# Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install opencv-python mediapipe scikit-learn numpy
```

---

## 🧪 Steps to Run the Project

### ✅ Step 1: Collect Hand Gesture Images

```bash
python collectimages.py
```

- You’ll be prompted to collect images for 3 classes (0, 1, 2).
- Press `q` to start capturing 100 images per class.
- Images are saved in `./data/<class_id>/`.

---

### ✅ Step 2: Create Dataset from Images

```bash
python createdtaset.py
```

- Uses MediaPipe to extract hand landmark coordinates.
- Saves features and labels to `data.pickle`.

---

### ✅ Step 3: Train the Classifier

```bash
python trainclassifier.py
```

- Trains a Random Forest model on the landmark data.
- Saves the trained model to `model.p`.
- Prints accuracy on a test set.

---

### ✅ Step 4: Run Real-Time Inference

```bash
python inferenceclassifier.py
```

- Opens your webcam.
- Detects hand landmarks and classifies gestures in real-time.
- Press `q` to quit the stream.

---

## 🏷️ Gesture Label Mapping

```python
labels_dict = {
    0: 'ok👍',
    1: 'fuck',
    2: 'fist👊'
}
```

Feel free to change the gestures or labels by editing:

- Folder names in `./data/`
- `labels_dict` in `inferenceclassifier.py`

---

## 📸 Example Output

- Real-time webcam stream
- Predicted gesture label appears on top of the hand

---
