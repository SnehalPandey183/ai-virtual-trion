import cv2
import numpy as np
import math

class HeadPoseEstimator:
    """
    Estimates the 3D head pose (yaw, pitch, roll, depth, and translation)
    from facial landmarks using cv2.solvePnP.
    """
    def __init__(self):
        # 3D model points in coordinate system where nose tip is (0,0,0)
        # Coordinates mimic standard human facial proportions in mm
        self.model_points = np.array([
            (0.0, 0.0, 0.0),        # Nose tip
            (0.0, -63.6, -12.5),    # Chin
            (-43.3, 32.7, -26.0),   # Screen-left eye outer corner (face's right eye outer corner)
            (43.3, 32.7, -26.0),    # Screen-right eye outer corner (face's left eye outer corner)
            (-28.9, -28.9, -24.1),  # Screen-left mouth corner (face's right mouth corner)
            (28.9, -28.9, -24.1)    # Screen-right mouth corner (face's left mouth corner)
        ], dtype=np.float32)

    def estimate(self, landmarks, frame_size):
        """
        Estimates pose based on 468 landmarks.
        Returns a dict containing rotation/translation vectors, Euler angles, depth, and scale.
        """
        h, w = frame_size
        
        # Select the 6 PnP landmarks from the MediaPipe face mesh
        # 4: Nose tip, 152: Chin, 33: Right eye outer corner (screen left), 
        # 263: Left eye outer corner (screen right), 61: Right mouth corner (screen left), 
        # 291: Left mouth corner (screen right)
        image_points = np.array([
            landmarks[4][:2],
            landmarks[152][:2],
            landmarks[33][:2],
            landmarks[263][:2],
            landmarks[61][:2],
            landmarks[291][:2]
        ], dtype=np.float32)

        # Camera intrinsics matrix
        focal_length = w
        center = (w / 2, h / 2)
        camera_matrix = np.array([
            [focal_length, 0, center[0]],
            [0, focal_length, center[1]],
            [0, 0, 1]
        ], dtype=np.float32)

        dist_coeffs = np.zeros((4, 1), dtype=np.float32) # Assume zero lens distortion

        success, rvec, tvec = cv2.solvePnP(
            self.model_points, image_points, camera_matrix, dist_coeffs, flags=cv2.SOLVEPNP_ITERATIVE
        )

        if not success:
            return None

        # Compute rotation matrix from rotation vector
        rmat, _ = cv2.Rodrigues(rvec)

        # Calculate Euler angles (yaw, pitch, roll) in degrees
        sy = math.sqrt(rmat[0, 0] * rmat[0, 0] + rmat[1, 0] * rmat[1, 0])
        singular = sy < 1e-6
        if not singular:
            pitch = math.atan2(rmat[2, 1], rmat[2, 2])
            yaw = math.atan2(-rmat[2, 0], sy)
            roll = math.atan2(rmat[1, 0], rmat[0, 0])
        else:
            pitch = math.atan2(-rmat[1, 2], rmat[1, 1])
            yaw = math.atan2(-rmat[2, 0], sy)
            roll = 0.0

        # Convert to degrees
        pitch = float(pitch * 180.0 / math.pi)
        yaw = float(yaw * 180.0 / math.pi)
        roll = float(roll * 180.0 / math.pi)

        # Face width: outer right cheek (234) to outer left cheek (454)
        face_width = float(np.linalg.norm(landmarks[454] - landmarks[234]))

        # Interocular distance: distance between outer eye corners
        interocular_distance = float(np.linalg.norm(landmarks[263] - landmarks[33]))

        # Distance/depth from camera (Z coordinate of translation vector)
        depth = float(tvec[2][0])

        # Head tilt angle calculated directly from eyes in screen-space for robustness
        screen_roll = float(math.atan2(landmarks[263][1] - landmarks[33][1],
                                      landmarks[263][0] - landmarks[33][0]) * 180.0 / math.pi)

        return {
            'rvec': rvec,
            'tvec': tvec,
            'rmat': rmat,
            'yaw': yaw,
            'pitch': pitch,
            'roll': roll,
            'screen_roll': screen_roll,
            'depth': depth,
            'face_width': face_width,
            'interocular_distance': interocular_distance,
            'camera_matrix': camera_matrix.tolist()
        }
