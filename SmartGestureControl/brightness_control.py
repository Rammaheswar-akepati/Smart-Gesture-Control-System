import screen_brightness_control as sbc
import numpy as np


class BrightnessController:

    def __init__(self):

        pass

    def set_brightness(self, distance):

        brightness = np.interp(
            distance,
            [30, 220],
            [0, 100]
        )

        sbc.set_brightness(
            int(brightness)
        )

    def get_brightness(self):

        return sbc.get_brightness()[0]