import cv2
import mediapipe as mp


class HandTracker:

    def __init__(self):

        self.mpHands = mp.solutions.hands

        self.hands = self.mpHands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )

        self.mpDraw = mp.solutions.drawing_utils

        # Finger Tip Landmark IDs
        self.tip_ids = [4, 8, 12, 16, 20]

    def find_hands(self, img):

        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        self.results = self.hands.process(imgRGB)

        if self.results.multi_hand_landmarks:

            for handLms in self.results.multi_hand_landmarks:

                self.mpDraw.draw_landmarks(
                    img,
                    handLms,
                    self.mpHands.HAND_CONNECTIONS
                )

        return img

    def find_position(self, img):

        landmark_list = []

        if self.results.multi_hand_landmarks:

            hand = self.results.multi_hand_landmarks[0]

            h, w, c = img.shape

            for id, lm in enumerate(hand.landmark):

                cx = int(lm.x * w)
                cy = int(lm.y * h)

                landmark_list.append([id, cx, cy])

        return landmark_list

    def get_landmark(self, landmark_list, landmark_id):

        if len(landmark_list) != 0:

            return (
                landmark_list[landmark_id][1],
                landmark_list[landmark_id][2]
            )

        return None, None

    def find_distance(self, p1, p2):

        x1, y1 = p1
        x2, y2 = p2

        distance = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5

        return distance

    # ------------------------------------
    # NEW FUNCTION
    # ------------------------------------

    def fingers_up(self, landmark_list):

        """
        Returns:
        [Thumb, Index, Middle, Ring, Little]

        Example:
        [0,1,1,0,0]
        """

        fingers = []

        if len(landmark_list) == 0:
            return fingers

        # Thumb
        if landmark_list[self.tip_ids[0]][1] > landmark_list[self.tip_ids[0]-1][1]:
            fingers.append(1)
        else:
            fingers.append(0)

        # Other Fingers
        for id in range(1, 5):

            if landmark_list[self.tip_ids[id]][2] < landmark_list[self.tip_ids[id]-2][2]:
                fingers.append(1)
            else:
                fingers.append(0)

        return fingers