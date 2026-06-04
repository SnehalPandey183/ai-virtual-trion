import cv2
import os
import numpy as np

class AccessoryRenderer:
    """
    Loads, caches, warps, and renders PNG accessories in 3D perspective
    onto the user's face frame using cv2.warpPerspective. Also applies AR lipstick.
    """
    def __init__(self):
        self.asset_cache = {}
        
        # Define 3D bounds for each accessory type in PnP coordinates (origin = nose tip)
        # Coordinates: X (right), Y (up), Z (forward/out of screen)
        self.configs = {
            'glasses': {
                # Centered slightly above nose tip (Y=24.0) and sitting on nose bridge (Z=-20.0)
                'corners_3d': np.array([
                    [-62.0, 52.0, -22.0],   # Top-Left
                    [62.0, 52.0, -22.0],    # Top-Right
                    [-62.0, 2.0, -22.0],    # Bottom-Left
                    [62.0, 2.0, -22.0]      # Bottom-Right
                ], dtype=np.float32)
            },
            'tiara': {
                # High on the forehead / hairline
                'corners_3d': np.array([
                    [-55.0, 105.0, -32.0],   # Top-Left
                    [55.0, 105.0, -32.0],    # Top-Right
                    [-55.0, 45.0, -32.0],    # Bottom-Left
                    [55.0, 45.0, -32.0]      # Bottom-Right
                ], dtype=np.float32)
            },
            'necklace': {
                # Placed below the chin around the neck area
                'corners_3d': np.array([
                    [-65.0, -85.0, -10.0],   # Top-Left
                    [65.0, -85.0, -10.0],    # Top-Right
                    [-65.0, -185.0, -10.0],  # Bottom-Left
                    [65.0, -185.0, -10.0]    # Bottom-Right
                ], dtype=np.float32)
            },
            'earrings_left': {
                # Left earlobe area (screen-left)
                'corners_3d': np.array([
                    [-82.0, -3.0, -45.0],    # Top-Left
                    [-62.0, -3.0, -45.0],    # Top-Right
                    [-82.0, -43.0, -45.0],   # Bottom-Left
                    [-62.0, -43.0, -45.0]    # Bottom-Right
                ], dtype=np.float32)
            },
            'earrings_right': {
                # Right earlobe area (screen-right)
                'corners_3d': np.array([
                    [62.0, -3.0, -45.0],     # Top-Left
                    [82.0, -3.0, -45.0],     # Top-Right
                    [62.0, -43.0, -45.0],    # Bottom-Left
                    [82.0, -43.0, -45.0]     # Bottom-Right
                ], dtype=np.float32)
            },
            'apparel': {
                # Placed lower on the torso
                'corners_3d': np.array([
                    [-185.0, -100.0, -10.0],  # Top-Left
                    [185.0, -100.0, -10.0],   # Top-Right
                    [-185.0, -400.0, -10.0],  # Bottom-Left
                    [185.0, -400.0, -10.0]    # Bottom-Right
                ], dtype=np.float32)
            }
        }

        # MediaPipe FaceMesh Indices for Lips
        self.OUTER_LIPS = [61, 185, 40, 39, 37, 0, 267, 269, 270, 409, 291, 375, 321, 405, 314, 17, 84, 181, 91, 146]
        self.INNER_LIPS = [78, 191, 80, 81, 82, 13, 312, 311, 310, 415, 308, 324, 318, 402, 317, 14, 87, 178, 88, 95]
        
        self.LIPSTICK_COLORS = {
            'red': (20, 20, 220),       # Cherry Red (B, G, R)
            'pink': (150, 110, 240),    # Rose Pink
            'plum': (70, 25, 120),      # Wine Plum
            'coral': (80, 120, 240),    # Peach Coral
            'nude': (110, 130, 175)     # Warm Nude
        }

    def _get_category_key(self, file_path):
        """Maps filename/filepath digits to the config category key."""
        filename = os.path.basename(file_path)
        digits = ''.join(filter(str.isdigit, filename))
        if not digits:
            return None
            
        val = int(digits)
        category_num = (val // 10) % 10
        
        mapping = {
            1: 'necklace',
            2: 'earrings',
            3: 'tiara',
            4: 'apparel',
            6: 'glasses'
        }
        return mapping.get(category_num)

    def _load_asset(self, file_path):
        """Loads and caches PNG assets, preserving the alpha channel."""
        if file_path in self.asset_cache:
            return self.asset_cache[file_path]

        if not os.path.exists(file_path):
            return None

        # Load with alpha channel (IMREAD_UNCHANGED)
        asset = cv2.imread(file_path, cv2.IMREAD_UNCHANGED)
        if asset is not None:
            self.asset_cache[file_path] = asset
        return asset

    def _blend(self, frame, warped_overlay):
        """Blends a BGRA warped image onto the BGR frame."""
        if warped_overlay is None:
            return frame

        # Extract color channels and normalized alpha channel
        overlay_bgr = warped_overlay[:, :, :3]
        overlay_alpha = warped_overlay[:, :, 3] / 255.0
        overlay_alpha_3d = np.expand_dims(overlay_alpha, axis=2)

        # Vectorized alpha blending
        frame[:, :, :3] = (frame[:, :, :3] * (1.0 - overlay_alpha_3d) + 
                           overlay_bgr * overlay_alpha_3d).astype(np.uint8)
        return frame

    def render_accessory(self, frame, file_path, pose):
        """
        Projects and warps the accessory specified in file_path onto the frame.
        """
        if file_path is None or pose is None:
            return frame

        asset = self._load_asset(file_path)
        if asset is None:
            return frame

        category = self._get_category_key(file_path)
        if not category:
            return frame

        h_f, w_f, _ = frame.shape
        rvec, tvec = pose['rvec'], pose['tvec']
        camera_matrix = np.array(pose['camera_matrix'], dtype=np.float32)
        dist_coeffs = np.zeros((4, 1), dtype=np.float32)

        h_a, w_a, _ = asset.shape
        src_points = np.array([
            [0, 0],
            [w_a - 1, 0],
            [0, h_a - 1],
            [w_a - 1, h_a - 1]
        ], dtype=np.float32)

        if category == 'earrings':
            # Render left and right earrings separately
            for sub_cat in ['earrings_left', 'earrings_right']:
                corners_3d = self.configs[sub_cat]['corners_3d']
                dst_points_2d, _ = cv2.projectPoints(
                    corners_3d, rvec, tvec, camera_matrix, dist_coeffs
                )
                dst_points = dst_points_2d.reshape(-1, 2).astype(np.float32)

                M = cv2.getPerspectiveTransform(src_points, dst_points)
                warped = cv2.warpPerspective(asset, M, (w_f, h_f), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0,0,0,0))
                frame = self._blend(frame, warped)
        else:
            # Render standard single accessory
            corners_3d = self.configs[category]['corners_3d']
            dst_points_2d, _ = cv2.projectPoints(
                corners_3d, rvec, tvec, camera_matrix, dist_coeffs
            )
            dst_points = dst_points_2d.reshape(-1, 2).astype(np.float32)

            M = cv2.getPerspectiveTransform(src_points, dst_points)
            warped = cv2.warpPerspective(asset, M, (w_f, h_f), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0,0,0,0))
            frame = self._blend(frame, warped)

        return frame

    def render_lipstick(self, frame, landmarks, lipstick_color):
        """Applies AR lipstick to the lips based on MediaPipe landmarks."""
        if not lipstick_color or lipstick_color == 'none' or landmarks is None:
            return frame

        color_bgr = self.LIPSTICK_COLORS.get(lipstick_color.lower())
        if not color_bgr:
            return frame

        # Create lip mask
        mask = np.zeros(frame.shape[:2], dtype=np.uint8)
        
        outer_pts = np.array([landmarks[idx][:2] for idx in self.OUTER_LIPS], dtype=np.int32)
        inner_pts = np.array([landmarks[idx][:2] for idx in self.INNER_LIPS], dtype=np.int32)
        
        cv2.fillPoly(mask, [outer_pts], 255)
        cv2.fillPoly(mask, [inner_pts], 0)

        # Smooth lip mask for a natural blend
        mask = cv2.GaussianBlur(mask, (5, 5), 0)
        mask_3d = np.repeat(mask[:, :, np.newaxis], 3, axis=2) / 255.0

        # Create solid shade layer
        lipstick_img = np.full_like(frame, color_bgr, dtype=np.uint8)
        
        # Blend lipstick color layer with opacity
        opacity = 0.42
        blended_lips = cv2.addWeighted(frame, 1.0 - opacity, lipstick_img, opacity, 0)

        # Apply lipstick layer using the smooth mask
        frame = (frame * (1.0 - mask_3d) + blended_lips * mask_3d).astype(np.uint8)
        return frame
