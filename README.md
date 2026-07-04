# Hand Sign Recognition using American Sign Language (ASL)

A real-time hand sign recognition system that detects **American Sign Language (ASL)** alphabets using **MediaPipe**, **OpenCV**, and a **Random Forest Classifier**. The project includes custom dataset creation, model training, live prediction, and speech output.

---

## Overview

This project recognizes ASL hand gestures captured through a webcam. Instead of using image datasets directly, a **custom dataset of hand landmark coordinates** was created using MediaPipe. The extracted coordinates were used to train a Random Forest Classifier capable of recognizing ASL alphabets in real time.

The predicted alphabet is displayed on the screen and can also be converted into speech using a text-to-speech module.

---

## Features

- Real-time ASL alphabet recognition
- Custom dataset generation
- MediaPipe hand landmark detection
- Random Forest Classifier
- Live webcam prediction
- Speech output using Text-to-Speech
- Model saving using Pickle
- Coordinate-based feature extraction

---

## Workflow

1. Capture live video from webcam.
2. Detect hand landmarks using MediaPipe.
3. Extract the 21 hand landmark coordinates.
4. Store landmark coordinates in a CSV dataset.
5. Train a Random Forest Classifier.
6. Save the trained model as a `.pkl` file.
7. Load the model for real-time prediction.
8. Display the predicted ASL alphabet.
9. Convert the prediction into speech.

---

## Machine Learning Pipeline

```
Webcam
   │
   ▼
MediaPipe Hand Detection
   │
   ▼
Extract 21 Hand Landmark Coordinates
   │
   ▼
Create Custom CSV Dataset
   │
   ▼
Train Random Forest Classifier
   │
   ▼
Save Model (.pkl)
   │
   ▼
Real-Time Prediction
   │
   ▼
Speech Output
```

---

## Dataset

Unlike traditional image-based datasets, this project uses a **custom coordinate dataset** generated from MediaPipe hand landmarks.

Each sample contains:

- 21 hand landmarks
- X coordinate
- Y coordinate
- Gesture label

The dataset is stored in:

```
gesture_data.csv
```

---

## Model

**Machine Learning Algorithm**

- Random Forest Classifier

The trained model is stored as:

```
asl_alphabet_model.pkl
```

---

## Technologies Used

- Python
- OpenCV
- MediaPipe
- NumPy
- Pandas
- Scikit-learn
- Pickle
- Text-to-Speech

---

## Project Structure

```text
hand-sign-recognition-using-asl/
│
├── collect_data.py
├── train_model.py
├── asl_live.py
├── SpeechToText.py
├── gesture_data.csv
├── asl_alphabet_model.pkl
├── README.md
└── Hand_Sign_Recognition_Report.pdf
```

---

## Applications

- Sign Language Recognition
- Human Computer Interaction
- Assistive Technology
- Accessibility Systems
- Smart Communication Devices
- Educational Tools

---

## Future Improvements

- Recognize complete words and sentences
- Deep Learning-based recognition using CNN or LSTM
- Dynamic gesture recognition
- Mobile application deployment
- Multi-hand gesture recognition
- Cloud-based prediction
- Support for multiple sign languages

---

## References

1. MediaPipe Hands Documentation
2. OpenCV Documentation
3. Scikit-learn Documentation
4. Random Forest Classifier Documentation

---

## Author

**Revanth S**

B.Tech Artificial Intelligence & Data Science

Amrita Vishwa Vidyapeetham

---

⭐ If you found this project useful, consider giving it a star.
