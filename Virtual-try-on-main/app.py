from flask import Flask, render_template, Response, request, jsonify
import base64
import numpy as np
import cv2
import json

from landmark_detection import LandmarkDetector
from head_pose import HeadPoseEstimator
from smoothing import PoseSmoother
from accessory_renderer import AccessoryRenderer

app = Flask(__name__)

# Initialize global tracking systems
detector = LandmarkDetector()
pose_estimator = HeadPoseEstimator()
smoother = PoseSmoother()
renderer = AccessoryRenderer()

face_lost_counter = 0

@app.route('/tryon/<file_path>', methods=['POST', 'GET'])
def tryon(file_path):
    """Renders the virtual try-on studio page."""
    file_path = file_path.replace(',', '/')
    return render_template("checkout.html", file_path=file_path)

@app.route('/upload_frame', methods=['POST'])
def process_frame_upload():
    """
    Receives frame and configuration, detects face landmarks, estimates pose,
    warps the selected accessory in 3D, applies lipstick, and returns the result.
    """
    global face_lost_counter
    if 'frame' not in request.files:
        return jsonify({'error': 'No frame uploaded'}), 400

    file = request.files['frame']
    json_data = request.form.get('json_data', '{}')
    data = json.loads(json_data)
    file_path = data.get('file_path', '')
    lipstick_color = data.get('lipstick_color', 'none')
    
    # Read frame image bytes
    filestr = file.read()
    npimg = np.frombuffer(filestr, np.uint8)
    frame = cv2.imdecode(npimg, cv2.IMREAD_COLOR)

    if frame is None:
        return jsonify({'error': 'Decoding failed'}), 400

    h, w, _ = frame.shape
    landmarks = detector.detect(frame)

    if landmarks is not None:
        face_lost_counter = 0
        pose = pose_estimator.estimate(landmarks, (h, w))
        if pose:
            smoothed_pose = smoother.smooth(pose)
            
            # 1. Warp & overlay accessory in 3D perspective
            if file_path:
                frame = renderer.render_accessory(frame, file_path, smoothed_pose)
                
            # 2. Apply lipstick AR shading
            if lipstick_color and lipstick_color != 'none':
                frame = renderer.render_lipstick(frame, landmarks, lipstick_color)
    else:
        face_lost_counter += 1
        # Reset smoothing filters if tracking is lost for multiple frames
        if face_lost_counter > 8:
            smoother.reset()

    # Encode BGR image to JPEG base64 string
    ret, jpeg = cv2.imencode('.jpg', frame, [int(cv2.IMWRITE_JPEG_QUALITY), 88])
    if ret:
        encoded_img = base64.b64encode(jpeg.tobytes()).decode('utf-8')
        return jsonify({'image': encoded_img})
    else:
        return jsonify({'error': 'Failed to encode processed frame'}), 500


@app.route('/landmarks', methods=['POST'])
def get_landmarks():
    """
    Translates MediaPipe landmarks into standard dlib-68 compatible format
    along with estimated head pose matrices, supporting Three.js client rendering.
    """
    global face_lost_counter
    if 'frame' not in request.files:
        return jsonify({'error': 'No frame uploaded'}), 400

    file = request.files['frame']
    filestr = file.read()
    npimg = np.frombuffer(filestr, np.uint8)
    frame = cv2.imdecode(npimg, cv2.IMREAD_COLOR)

    if frame is None:
        return jsonify({'error': 'Decoding failed'}), 400

    h, w, _ = frame.shape
    landmarks = detector.detect(frame)

    if landmarks is not None:
        face_lost_counter = 0
        pose = pose_estimator.estimate(landmarks, (h, w))
        if pose:
            smoothed_pose = smoother.smooth(pose)

            # Map the landmarks accessed by checkout.js to a dlib-compatible 68-point structure
            dlib_pts = [[0, 0] for _ in range(68)]
            dlib_pts[36] = [int(landmarks[33][0]), int(landmarks[33][1])]
            dlib_pts[45] = [int(landmarks[263][0]), int(landmarks[263][1])]
            dlib_pts[30] = [int(landmarks[4][0]), int(landmarks[4][1])]
            dlib_pts[2] = [int(landmarks[234][0]), int(landmarks[234][1])]
            dlib_pts[3] = [int(landmarks[127][0]), int(landmarks[127][1])]
            dlib_pts[13] = [int(landmarks[356][0]), int(landmarks[356][1])]
            dlib_pts[14] = [int(landmarks[454][0]), int(landmarks[454][1])]

            res = {
                'landmarks': dlib_pts,
                'bbox': [0, 0, w, h],
                'rvec': smoothed_pose['rvec'].flatten().tolist(),
                'tvec': smoothed_pose['tvec'].flatten().tolist(),
                'depth': smoothed_pose['depth'],
                'rotation_matrix': smoothed_pose['rmat'].flatten().tolist(),
                'camera_matrix': smoothed_pose['camera_matrix'],
                'face_width': smoothed_pose['face_width'],
                'interocular_distance': smoothed_pose['interocular_distance'],
                'left_ear': [int(landmarks[234][0]), int(landmarks[234][1])],
                'right_ear': [int(landmarks[454][0]), int(landmarks[454][1])],
                'chin': [int(landmarks[152][0]), int(landmarks[152][1])],
                'nose': [int(landmarks[4][0]), int(landmarks[4][1])]
            }
            return jsonify({'result': res})
    else:
        face_lost_counter += 1
        if face_lost_counter > 8:
            smoother.reset()

    return jsonify({'error': 'No face detected'}), 404


@app.route('/')
def index():
    """Renders the landing showroom page."""
    return render_template('index.html')


if __name__ == '__main__':
    # Start the production-ready server structure
    app.run(debug=True, port=5001)
