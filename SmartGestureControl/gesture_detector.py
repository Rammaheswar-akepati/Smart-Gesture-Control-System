class GestureDetector:

    def __init__(self):

        self.click_threshold = 40

        self.scroll_threshold = 50

    def detect(
        self,
        tracker,
        landmark_list
    ):

        if len(landmark_list) == 0:
            return "NONE"

        # -------------------------
        # Get Finger Tips
        # -------------------------

        thumb = tracker.get_landmark(
            landmark_list,
            4
        )

        index = tracker.get_landmark(
            landmark_list,
            8
        )

        middle = tracker.get_landmark(
            landmark_list,
            12
        )

        ring = tracker.get_landmark(
            landmark_list,
            16
        )

        # -------------------------
        # Distances
        # -------------------------

        left_click_distance = tracker.find_distance(
            thumb,
            index
        )

        right_click_distance = tracker.find_distance(
            thumb,
            middle
        )

        double_click_distance = tracker.find_distance(
            thumb,
            ring
        )

        # -------------------------
        # Future Gestures
        # -------------------------

        scroll_mode = False
        volume_mode = False
        brightness_mode = False
        draw_mode = False
        presentation_mode = False

        # -------------------------
        # Click Gestures
        # -------------------------

        if left_click_distance < self.click_threshold:

            return "LEFT"

        elif right_click_distance < self.click_threshold:

            return "RIGHT"

        elif double_click_distance < self.click_threshold:

            return "DOUBLE"

        elif scroll_mode:

            return "SCROLL"

        elif volume_mode:

            return "VOLUME"

        elif brightness_mode:

            return "BRIGHTNESS"

        elif draw_mode:

            return "DRAW"

        elif presentation_mode:

            return "PRESENTATION"

        return "NONE"