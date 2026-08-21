from ctypes import cast, POINTER

from comtypes import CLSCTX_ALL

from pycaw.pycaw import (
    AudioUtilities,
    IAudioEndpointVolume
)

import numpy as np


class VolumeController:

    def __init__(self):

        devices = AudioUtilities.GetSpeakers()

        interface = devices.Activate(
            IAudioEndpointVolume._iid_,
            CLSCTX_ALL,
            None
        )

        self.volume = cast(
            interface,
            POINTER(IAudioEndpointVolume)
        )

        self.min_volume, self.max_volume, _ = (
            self.volume.GetVolumeRange()
        )

    def set_volume(self, distance):

        volume = np.interp(
            distance,
            [30, 220],
            [self.min_volume, self.max_volume]
        )

        self.volume.SetMasterVolumeLevel(
            volume,
            None
        )

    def get_volume_percentage(self):

        current = self.volume.GetMasterVolumeLevel()

        percentage = np.interp(
            current,
            [self.min_volume, self.max_volume],
            [0, 100]
        )

        return int(percentage)