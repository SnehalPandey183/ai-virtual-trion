import os
import urllib.request
import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

class LandmarkDetector:
    """
    Handles MediaPipe Tasks Face Landmarker initialization and inference.
    Supports auto-download of the model file and runs cleanly on Python 3.13.
    """
    def __init__(self, model_path="data/face_landmarker.task"):
        self.model_path = model_path
        
        # Ensure directories exist
        dir_name = os.path.dirname(self.model_path)
        if dir_name:
            os.makedirs(dir_name, exist_ok=True)
            
        # Download pre-trained face landmarker model if missing
        if not os.path.exists(self.model_path):
            url = "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task"
            print(f"Downloading face landmarker model from {url}...")
            urllib.request.urlretrieve(url, self.model_path)
            print("Model download complete!")

        # Configure Face Landmarker Options
        base_options = python.BaseOptions(model_asset_path=self.model_path)
        options = vision.FaceLandmarkerOptions(
            base_options=base_options,
            output_face_blendshapes=True,
            output_facial_transformation_matrixes=True,
            num_faces=1
        )
        self.detector = vision.FaceLandmarker.create_from_options(options)

    def detect(self, frame):
        """
        Detects facial landmarks on a BGR frame.
        Returns:
            np.ndarray of shape (468, 3) with (x, y, z) pixel-scale coordinates,
            or None if no face is detected.
        """
        if frame is None:
            return None
            
        h, w, _ = frame.shape
        # Convert BGR frame to RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Wrap frame in MediaPipe Image format
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
        detection_result = self.detector.detect(mp_image)

        if not detection_result.face_landmarks:
            return None

        # Extract landmarks of the first detected face
        face_landmarks = detection_result.face_landmarks[0]
        
        # Convert normalized landmarks to absolute pixel coordinates
        landmarks = []
        for lm in face_landmarks:
            x = int(lm.x * w)
            y = int(lm.y * h)
            z = lm.z * w  # Proportional depth scaling
            landmarks.append([x, y, z])
            
        # Return first 468 landmarks (excluding iris coordinates for backward-compatibility)
        return np.array(landmarks[:468], dtype=np.float32)

    def close(self):
        """Closes the MediaPipe detector."""
        self.detector.close()
