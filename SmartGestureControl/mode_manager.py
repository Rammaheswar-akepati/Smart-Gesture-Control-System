class ModeManager:

    def __init__(self):

        self.current_mode = "MOUSE"

        self.modes = [
            "MOUSE",
            "MEDIA",
            "PRESENTATION",
            "DRAW"
        ]

    def get_mode(self):

        return self.current_mode

    def set_mode(self, mode):

        if mode in self.modes:

            self.current_mode = mode

    def next_mode(self):

        index = self.modes.index(self.current_mode)

        index = (index + 1) % len(self.modes)

        self.current_mode = self.modes[index]

        return self.current_mode