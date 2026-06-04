import numpy as np

class ExponentialSmoother:
    """
    Applies exponential moving average smoothing to arrays or scalars.
    Formula: S_t = alpha * Y_t + (1 - alpha) * S_{t-1}
    """
    def __init__(self, alpha=0.3):
        self.alpha = alpha
        self.state = None

    def smooth(self, value):
        if self.state is None:
            self.state = np.copy(value)
        else:
            self.state = self.alpha * np.copy(value) + (1.0 - self.alpha) * self.state
        return self.state

    def reset(self):
        self.state = None


class PoseSmoother:
    """
    Groups individual smoothers to stabilize the translation (tvec),
    rotation (rvec), face width, and other continuous parameters.
    """
    def __init__(self, alpha_pos=0.35, alpha_rot=0.25, alpha_size=0.35):
        self.tvec_smoother = ExponentialSmoother(alpha_pos)
        self.rvec_smoother = ExponentialSmoother(alpha_rot)
        self.width_smoother = ExponentialSmoother(alpha_size)
        self.interocular_smoother = ExponentialSmoother(alpha_size)
        self.roll_smoother = ExponentialSmoother(alpha_rot)
        self.yaw_smoother = ExponentialSmoother(alpha_rot)
        self.pitch_smoother = ExponentialSmoother(alpha_rot)

    def smooth(self, pose):
        """
        Smooths the estimated pose parameters.
        Modifies and returns the pose dictionary with smoothed values.
        """
        if pose is None:
            return None

        smoothed_pose = pose.copy()
        
        # Smooth vectors and scalars
        smoothed_pose['tvec'] = self.tvec_smoother.smooth(pose['tvec'])
        smoothed_pose['rvec'] = self.rvec_smoother.smooth(pose['rvec'])
        smoothed_pose['face_width'] = float(self.width_smoother.smooth(pose['face_width']))
        smoothed_pose['interocular_distance'] = float(self.interocular_smoother.smooth(pose['interocular_distance']))
        smoothed_pose['roll'] = float(self.roll_smoother.smooth(pose['roll']))
        smoothed_pose['yaw'] = float(self.yaw_smoother.smooth(pose['yaw']))
        smoothed_pose['pitch'] = float(self.pitch_smoother.smooth(pose['pitch']))
        
        return smoothed_pose

    def reset(self):
        """Resets all internal filter states (e.g., when a user leaves the screen)."""
        self.tvec_smoother.reset()
        self.rvec_smoother.reset()
        self.width_smoother.reset()
        self.interocular_smoother.reset()
        self.roll_smoother.reset()
        self.yaw_smoother.reset()
        self.pitch_smoother.reset()
