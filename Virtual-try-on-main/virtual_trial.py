import cv2, os
import dlib
from imutils import face_utils, rotate_bound
import math
import numpy as np

ACTIVE_IMAGES = [0 for i in range(10)]
SPRITES = [0 for i in range(10)]
IMAGES = {i: [] for i in range(10)}
PHOTOS = {i: [] for i in range(10)}
IMAGE_CACHE = {}

LIPSTICK_COLORS = {
    'red': (20, 20, 220),       # Cherry Red (B, G, R)
    'pink': (150, 110, 240),    # Rose Pink
    'plum': (70, 25, 120),      # Wine Plum
    'coral': (80, 120, 240),    # Peach Coral
    'nude': (110, 130, 175)     # Warm Nude
}

# Initialize models globally to avoid re-loading on every frame
print("Initializing dlib models...")
DETECTOR = dlib.get_frontal_face_detector()
MODEL_PATH = "data/shape_predictor_68_face_landmarks.dat"
PREDICTOR = dlib.shape_predictor(MODEL_PATH)

def initialize_images_and_photos(file_path):
    global IMAGES, PHOTOS, IMAGE_CACHE
    if file_path in IMAGE_CACHE:
        return
    
    idx_str_l = file_path.split('/')
    idx_str = idx_str_l[-1]
    idx = int(''.join(filter(str.isdigit, idx_str)))
    idx = (idx // 10) % 10
    
    if os.path.isfile(file_path):
        sprite_image = cv2.imread(file_path, -1)
        if sprite_image is not None:
            IMAGES[idx].append(sprite_image)
            photo = cv2.resize(sprite_image, (150, 100))
            if idx not in PHOTOS:
                PHOTOS[idx] = []
            PHOTOS[idx].append(photo)
            IMAGE_CACHE[file_path] = (idx, len(IMAGES[idx]) - 1)

def put_sprite(num, k):
    global SPRITES, ACTIVE_IMAGES
    SPRITES[num] = 1
    ACTIVE_IMAGES[num] = k if SPRITES[num] else None

def draw_sprite(frame, sprite, x_offset, y_offset):
    (h, w) = (sprite.shape[0], sprite.shape[1])
    (imgH, imgW) = (frame.shape[0], frame.shape[1])
    
    # Clip sprite if it goes out of bounds
    if y_offset + h >= imgH: 
        sprite = sprite[0:imgH - y_offset, :, :]
        h = sprite.shape[0]
    if x_offset + w >= imgW: 
        sprite = sprite[:, 0:imgW - x_offset, :]
        w = sprite.shape[1]
    if y_offset < 0:
        sprite = sprite[abs(y_offset)::, :, :]
        h = sprite.shape[0]
        y_offset = 0
    if x_offset < 0: 
        sprite = sprite[:, abs(x_offset)::, :]
        w = sprite.shape[1]
        x_offset = 0
        
    if h <= 0 or w <= 0:
        return frame

    # Vectorized blending
    alpha = sprite[:, :, 3] / 255.0
    for c in range(3):
        frame[y_offset:y_offset + h, x_offset:x_offset + w, c] = \
            (sprite[:, :, c] * alpha + \
             frame[y_offset:y_offset + h, x_offset:x_offset + w, c] * (1.0 - alpha)).astype(np.uint8)
    return frame

def adjust_sprite2head(sprite, head_width, head_ypos, ontop=True):
    factor = 1.0 * head_width / sprite.shape[1]
    sprite = cv2.resize(sprite, (0, 0), fx=factor, fy=factor)
    y_orig = head_ypos - sprite.shape[0] if ontop else head_ypos
    if y_orig < 0: sprite = sprite[abs(y_orig)::, :, :]
    return sprite, max(y_orig, 0)

def apply_Haar_filter(img, haar_cascade, scaleFact=1.05, minNeigh=3, minSizeW=30):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return haar_cascade.detectMultiScale(gray, scaleFactor=scaleFact, minNeighbors=minNeigh, minSize=(minSizeW, minSizeW), flags=cv2.CASCADE_SCALE_IMAGE)

def get_face_boundbox(points, face_part):
    mapping = {1: points[17:22], 2: points[22:27], 3: points[36:42], 4: points[42:48], 5: points[29:36], 6: points[1:17], 7: points[0:6], 8: points[11:17]}
    x, y, w, h = calculate_boundbox(mapping.get(face_part, []))
    return x, y, w, h

def calculate_inclination(point1, point2):
    return 180 / math.pi * math.atan((float(point2[1] - point1[1])) / (point2[0] - point1[0]))

def calculate_boundbox(list_coordinates):
    x, y, w, h = min(list_coordinates[:, 0]), min(list_coordinates[:, 1]), max(list_coordinates[:, 0]) - min(list_coordinates[:, 0]), max(list_coordinates[:, 1]) - min(list_coordinates[:, 1])
    return x, y, w, h

def get_category_number(file_path):
    if not file_path:
        return -1
    parts = file_path.split('/')
    category_part = parts[-1]
    if category_part:
        digits = ''.join(filter(str.isdigit, category_part))
        if digits:
            val = int(digits)
            val = (val // 10) % 10
            return val
    return -1

def get_k(file_path):
    if not file_path:
        return -1
    parts = file_path.split('/')
    category_part = parts[-1]
    if category_part:
        digits = ''.join(filter(str.isdigit, category_part))
        if digits:
            val = int(digits)
            val = val % 10
            return val
    return -1

def apply_sprite(frame, sprite, w, x, y, angle, ontop=True):
    # Since sprite is already an image (numpy array), we don't need cv2.imread
    # Just apply the sprite directly
    #print("Applying sprite:")
    sprite = rotate_bound(sprite, angle)
    (sprite, y_final) = adjust_sprite2head(sprite, w, y, ontop)
    frame = draw_sprite(frame, sprite, x, y_final)

def process_frame(frame, file_path, lipstick_color='none'):
    global SPRITES, ACTIVE_IMAGES, IMAGES
    sprite_applied = False
    
    # Reset active indicators for each frame to prevent state leaks across sessions
    SPRITES = [0 for i in range(10)]
    ACTIVE_IMAGES = [0 for i in range(10)]
    
    if isinstance(frame, bytes):
        nparr = np.frombuffer(frame, np.uint8)
        frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    if frame is None or not hasattr(frame, 'shape'):
        return None
    
    if file_path:
        initialize_images_and_photos(file_path)

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Use full resolution (since input is already downsampled to 640x480 max) for highest face detection accuracy
    scale_factor = 1.0
    faces = DETECTOR(gray, 0)
    print(f"Detected {len(faces)} faces")
    
    for face in faces: 
        # Since scale_factor is 1.0, coordinates are 1:1
        x = int(face.left())
        y = int(face.top())
        w = int(face.width())
        h = int(face.height())
        
        # Create a dlib rectangle with original coordinates for the predictor
        orig_face = dlib.rectangle(x, y, x + w, y + h)
        shape = PREDICTOR(gray, orig_face)
        shape = face_utils.shape_to_np(shape)
        
        # Calculate key dimensions for better fitting
        face_width = np.linalg.norm(shape[16] - shape[0])
        face_height = np.linalg.norm(shape[8] - shape[27])
        incl = calculate_inclination(shape[17], shape[26])
        
        index = get_category_number(file_path)
        if index != -1:
            if file_path in IMAGE_CACHE:
                category_idx, sprite_idx = IMAGE_CACHE[file_path]
                put_sprite(category_idx, sprite_idx)
            else:
                k = get_k(file_path)
                if k != -1:
                    put_sprite(index, k)
        
        # Tiara (Category 3)
        if SPRITES[3]:
            # Center on the head using eyebrow landmarks
            tiara_w = int(face_width * 1.15)
            tiara_x = int((shape[0][0] + shape[16][0]) / 2 - tiara_w / 2)
            eyebrow_y = min(shape[19][1], shape[24][1])
            tiara_y = eyebrow_y - int(face_height * 0.28)
            apply_sprite(frame, IMAGES[3][ACTIVE_IMAGES[3]], tiara_w, tiara_x, tiara_y, incl, ontop=True)
            sprite_applied = True

        # Necklaces (Category 1)
        if SPRITES[1]:
            # Center perfectly on the chin landmark (shape[8])
            necklace_w = int(face_width * 1.15)
            necklace_x = int(shape[8][0] - necklace_w / 2)
            neck_y = shape[8][1] + int(face_height * 0.15)
            apply_sprite(frame, IMAGES[1][ACTIVE_IMAGES[1]], necklace_w, necklace_x, neck_y, incl, ontop=False)
            sprite_applied = True
        
        # Goggles (Category 6)
        if SPRITES[6]:
            # Center on eye level, position top of frame at eyebrow level
            goggles_w = int(face_width * 1.1)
            goggles_x = int((shape[0][0] + shape[16][0]) / 2 - goggles_w / 2)
            eye_y = int(np.mean(shape[36:48, 1]))
            goggles_y = eye_y - int(face_height * 0.14)
            apply_sprite(frame, IMAGES[6][ACTIVE_IMAGES[6]], goggles_w, goggles_x, goggles_y, incl, ontop=False)
            sprite_applied = True

        # Earrings (Category 2)
        if SPRITES[2]:
            # Left ear area (landmarks 0-1) - place completely outside left jaw point
            ear_w = int(face_width * 0.2)
            left_ear_x = shape[0][0] - ear_w + int(face_width * 0.03)
            left_ear_y = shape[1][1]
            apply_sprite(frame, IMAGES[2][ACTIVE_IMAGES[2]], ear_w, left_ear_x, left_ear_y, incl, ontop=False)
            
            # Right ear area (landmarks 15-16) - place completely outside right jaw point
            right_ear_x = shape[16][0] - int(face_width * 0.03)
            right_ear_y = shape[15][1]
            apply_sprite(frame, IMAGES[2][ACTIVE_IMAGES[2]], ear_w, right_ear_x, right_ear_y, incl, ontop=False)
            sprite_applied = True

#            if SPRITES[5]:
#                apply_sprite(image, IMAGES[5][ACTIVE_IMAGES[5]],w,x,y, incl, ontop = True)
        
        # Tops/Shirts (Category 4)
        if SPRITES[4]:
            # Center on body/chin landmark (shape[8])
            shirt_width = int(face_width * 4.2)
            shirt_x = int(shape[8][0] - shirt_width / 2)
            shirt_y = shape[8][1] + int(face_height * 0.4)
            apply_sprite(frame, IMAGES[4][ACTIVE_IMAGES[4]], shirt_width, shirt_x, shirt_y, incl, ontop=False)
            sprite_applied = True
            
        # Apply Lipstick if shade is selected
        if lipstick_color and lipstick_color != 'none':
            color_bgr = LIPSTICK_COLORS.get(lipstick_color.lower())
            if color_bgr:
                # Create mask for lips (outer lip - inner lip)
                mask = np.zeros(frame.shape[:2], dtype=np.uint8)
                cv2.fillPoly(mask, [shape[48:60]], 255)
                cv2.fillPoly(mask, [shape[60:68]], 0)
                
                # Smooth mask edges for natural appearance
                mask = cv2.GaussianBlur(mask, (5, 5), 0)
                
                # Blend color
                opacity = 0.45
                lipstick_img = np.full_like(frame, color_bgr, dtype=np.uint8)
                blend = cv2.addWeighted(frame, 1.0 - opacity, lipstick_img, opacity, 0)
                
                # Apply color using 3D mask
                mask_3d = np.repeat(mask[:, :, np.newaxis], 3, axis=2) / 255.0
                frame = (frame * (1.0 - mask_3d) + blend * mask_3d).astype(np.uint8)
    return frame
