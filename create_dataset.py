import os
import pickle

import mediapipe as mp
import cv2

mp_hands = mp.solutions.hands

# Initialize MediaPipe Hands module
hands = mp_hands.Hands(static_image_mode=True, min_detection_confidence=0.3)

DATA_DIR = './data'

data = []
labels = []

# Iterate through directories in DATA_DIR
for dir_ in os.listdir(DATA_DIR):
    # Construct the full path of the current item
    item_path = os.path.join(DATA_DIR, dir_)

    # Check if the current item is a directory
    if os.path.isdir(item_path):
        # Iterate through image files in the directory
        for img_path in os.listdir(item_path):
            data_aux = []
            x_ = []
            y_ = []

            # Read image
            img = cv2.imread(os.path.join(item_path, img_path))
            img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

            # Process image to detect hand landmarks
            results = hands.process(img_rgb)
            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    # Extract x, y coordinates of hand landmarks
                    for landmark in hand_landmarks.landmark:
                        x_.append(landmark.x)
                        y_.append(landmark.y)

                # Compute minimum x and y values
                min_x = min(x_)
                min_y = min(y_)

                # Normalize hand landmarks and append to data
                for i in range(len(hand_landmarks.landmark)):
                    x = hand_landmarks.landmark[i].x
                    y = hand_landmarks.landmark[i].y
                    data_aux.append(x - min_x)
                    data_aux.append(y - min_y)

                data.append(data_aux)
                labels.append(dir_)
    else:
        # Skip processing if the current item is not a directory
        continue

# Save processed data and labels into a pickle file
with open('data.pickle', 'wb') as f:
    pickle.dump({'data': data, 'labels': labels}, f)