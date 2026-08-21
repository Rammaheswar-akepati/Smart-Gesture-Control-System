import cv2
import time
import pyautogui
import numpy as np
from hand_tracker import HandTracker
from mouse_control import MouseController
from gesture_detector import GestureDetector
from mode_manager import ModeManager
from volume_control import VolumeController
from brightness_control import BrightnessController
from drawing_controller import DrawingController

# Safety Feature
pyautogui.FAILSAFE = True

cap = cv2.VideoCapture(0)

tracker = HandTracker()

screen_width, screen_height = pyautogui.size()

mouse = MouseController(
    screen_width,
    screen_height
)
detector = GestureDetector()
mode_manager = ModeManager()
volume = VolumeController()
brightness = BrightnessController()
drawing = DrawingController()

print(f"Screen Resolution: {screen_width} x {screen_height}")

prev_time = 0
control_margin = 120

# Media Control Variables
active_media_control = "VOLUME"
last_switch_time = 0
switch_delay = 1

# Scroll Variables
previous_scroll_y = 0
scroll_sensitivity = 15

while True:

    success, img = cap.read()
    img = cv2.flip(img, 1)

    if not success:
        print("Camera Read Failed")
        break

    img = tracker.find_hands(img)

    # Get current camera frame size
    h, w, c = img.shape
    drawing.create_canvas(
    w,
    h
    )

    # Control area rectangle
    cv2.rectangle(
        img,
        (control_margin, control_margin),
        (w - control_margin, h - control_margin),
        (255, 0, 255),
        2
    )

    landmark_list = tracker.find_position(img)
    fingers = tracker.fingers_up(landmark_list)

    if len(landmark_list) != 0:
        
       if len(landmark_list) != 0:

    # ==========================
    # MOUSE MODE
    # ==========================

        if mode_manager.get_mode() == "MOUSE":

            # Index Finger Tip
            x, y = tracker.get_landmark(landmark_list, 8)

            # Thumb Tip
            thumb_x, thumb_y = tracker.get_landmark(landmark_list, 4)

            # Middle Finger Tip
            middle_x, middle_y = tracker.get_landmark(
                landmark_list,
                12
            )

            # Ring Finger Tip
            ring_x, ring_y = tracker.get_landmark(
                landmark_list,
                16
            )

            # Distance between Thumb and Index
            left_click_distance = tracker.find_distance(
                (x, y),
                (thumb_x, thumb_y)
            )

            # Distance between Thumb and Middle
            right_click_distance = tracker.find_distance(
                (thumb_x, thumb_y),
                (middle_x, middle_y)
            )

            # Distance between Thumb and Ring
            double_click_distance = tracker.find_distance(
                (thumb_x, thumb_y),
                (ring_x, ring_y)
            )

            # Cursor works only when NOT in Scroll Mode
            if fingers != [0, 1, 1, 0, 0]:

                mouse.move_cursor(
                    x,
                    y,
                    w,
                    h
                )

            # Index Finger Circle
            cv2.circle(
                img,
                (x, y),
                15,
                (255, 0, 255),
                cv2.FILLED
            )

            # Thumb Circle
            cv2.circle(
                img,
                (thumb_x, thumb_y),
                15,
                (0, 255, 255),
                cv2.FILLED
            )

            # Middle Finger Circle
            cv2.circle(
                img,
                (middle_x, middle_y),
                15,
                (255, 0, 0),
                cv2.FILLED
            )

            # Ring Finger Circle
            cv2.circle(
                img,
                (ring_x, ring_y),
                15,
                (0, 255, 0),
                cv2.FILLED
            )

            # Coordinates
            cv2.putText(
                img,
                f"X:{x} Y:{y}",
                (20, 100),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

            # Distance Display
            cv2.putText(
                img,
                f"L:{int(left_click_distance)}  R:{int(right_click_distance)}  D:{int(double_click_distance)}",
                (20, 200),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 0),
                2
            )

            # Left Click
            if left_click_distance < 40:

                cv2.putText(
                    img,
                    "LEFT CLICK",
                    (20, 150),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 0, 255),
                    2
                )

                mouse.left_click()

            elif right_click_distance < 40:

                cv2.putText(
                    img,
                    "RIGHT CLICK",
                    (20, 250),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (255, 0, 0),
                    2
                )

                mouse.right_click()

            elif double_click_distance < 40:

                cv2.putText(
                    img,
                    "DOUBLE CLICK",
                    (20, 300),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 0),
                    2
                )

                mouse.double_click()

            # Scroll Mode
            if fingers == [0, 1, 1, 0, 0]:

                cv2.putText(
                    img,
                    "SCROLL MODE",
                    (20, 350),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (255, 255, 255),
                    2
                )

                if previous_scroll_y != 0:

                    difference = y - previous_scroll_y

                    if difference < -scroll_sensitivity:

                        mouse.scroll("UP")

                    elif difference > scroll_sensitivity:

                        mouse.scroll("DOWN")

                previous_scroll_y = y

            else:

                previous_scroll_y = 0

        # ==========================
        # MEDIA MODE
        # ==========================

        elif mode_manager.get_mode() == "MEDIA":

            cv2.putText(
                img,
                "MEDIA MODE",
                (20,120),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (255,0,255),
                2
            )
            
            # Index Finger
            x, y = tracker.get_landmark(
                landmark_list,
                8
            )

            # Thumb
            thumb_x, thumb_y = tracker.get_landmark(
                landmark_list,
                4
            )

            # Middle Finger
            middle_x, middle_y = tracker.get_landmark(
                landmark_list,
                12
            )
            
            # Distance
            distance = tracker.find_distance(
                (thumb_x, thumb_y),
                (x, y)
            )
            
            brightness_distance = tracker.find_distance(
            (thumb_x, thumb_y),
            (middle_x, middle_y)
            )

            current_time = time.time()

            # Switch to Volume Control
            if distance < 40:

                if current_time - last_switch_time > switch_delay:

                    active_media_control = "VOLUME"

                    last_switch_time = current_time

            # Switch to Brightness Control
            elif brightness_distance < 40:

                if current_time - last_switch_time > switch_delay:

                    active_media_control = "BRIGHTNESS"

                    last_switch_time = current_time
            # Control Volume
            if active_media_control == "VOLUME":

                volume.set_volume(distance)

            elif active_media_control == "BRIGHTNESS":

                brightness.set_brightness(
                    brightness_distance
                )
                        
            current_brightness = brightness.get_brightness()

            # Current Volume
            current_volume = volume.get_volume_percentage()

            cv2.putText(
                img,
                f"Volume : {current_volume}%",
                (20,170),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0,255,255),
                2
            )

            cv2.putText(
                img,
                f"Brightness : {current_brightness}%",
                (20,210),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255,255,0),
                2
            )
            cv2.putText(
                img,
                f"Active : {active_media_control}",
                (20,250),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0,255,0),
                2
            )
            
            if active_media_control == "VOLUME":

                gesture_name = "Thumb + Index"

                current_distance = distance

            else:

                gesture_name = "Thumb + Middle"

                current_distance = brightness_distance
                
            cv2.putText(
                img,
                f"Gesture : {gesture_name}",
                (20, 290),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255,255,255),
                2
            )

            cv2.putText(
                img,
                f"Distance : {int(current_distance)}",
                (20, 330),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255,255,255),
                2
            )
            
            # Draw Circles
            cv2.circle(
                img,
                (thumb_x, thumb_y),
                15,
                (0,255,255),
                cv2.FILLED
            )

            cv2.circle(
                img,
                (x,y),
                15,
                (255,0,255),
                cv2.FILLED
            )
            
            cv2.circle(
                img,
                (middle_x, middle_y),
                15,
                (255,0,0),
                cv2.FILLED
            )

            # Draw Line
            if active_media_control == "VOLUME":

                cv2.line(
                    img,
                    (thumb_x, thumb_y),
                    (x, y),
                    (0,255,0),
                    3
                )

            else:

                cv2.line(
                    img,
                    (thumb_x, thumb_y),
                    (middle_x, middle_y),
                    (255,0,0),
                    3
                )

        # ==========================
        # PRESENTATION MODE
        # ==========================

        elif mode_manager.get_mode() == "PRESENTATION":

            cv2.putText(
                img,
                "PRESENTATION MODE",
                (20, 120),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 255),
                2
            )

        # ==========================
        # DRAW MODE
        # ==========================

        elif mode_manager.get_mode() == "DRAW":

            # -----------------------------
            # Draw Toolbar
            # -----------------------------
            drawing.draw_toolbar(img)

            # -----------------------------
            # Draw Mode Title
            # -----------------------------
            cv2.putText(
                img,
                "DRAW MODE",
                (20, 100),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (0, 255, 255),
                2
            )

            cv2.putText(
                img,
                f"Tool : {drawing.get_current_color()}",
                (20,130),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255,255,255),
                2
            )

            cv2.putText(
                img,
                f"Brush : {drawing.brush_thickness}",
                (20, 160),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2
            )

            # -----------------------------
            # Get Finger Position
            # -----------------------------
            x, y = tracker.get_landmark(
                landmark_list,
                8
            )
            
            # -----------------------------
            # Toolbar
            # -----------------------------

            hovered = drawing.get_hovered_button(
                x,
                y
            )

            drawing.draw_hover(
                img,
                hovered
            )

            action = drawing.update_hover(
                hovered
            )
            
            if action == "color":

                tool = drawing.toolbar[hovered]

                drawing.set_color(
                    tool["color"],
                    tool["id"]
                )

            elif action == "brush_up":

                drawing.increase_brush()

            elif action == "brush_down":

                drawing.decrease_brush()

            elif action == "eraser":

                drawing.enable_eraser()

            elif action == "clear":

                drawing.clear_canvas()

            elif action == "save":

                drawing.save_canvas()

            # -----------------------------
            # Draw
            # -----------------------------
            if (
                len(fingers) >= 2
                and fingers[1] == 1
                and hovered is None
            ):

                    drawing.draw(
                        x,
                        y
                    )

            else:

                drawing.stop_drawing()

            # -----------------------------
            # Brush Preview
            # -----------------------------
            cv2.circle(
                img,
                (w-40,110),
                drawing.brush_thickness,
                drawing.brush_color,
                cv2.FILLED
            )

            # -----------------------------
            # Merge Canvas
            # -----------------------------
            canvas = drawing.show_canvas()

            img = cv2.addWeighted(
                img,
                0.7,
                canvas,
                0.3,
                0
            )
    # FPS
    current_time = time.time()

    if current_time != prev_time:
        fps = 1 / (current_time - prev_time)
    else:
        fps = 0

    prev_time = current_time

    cv2.putText(
        img,
        f"FPS: {int(fps)}",
        (20, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )
    
    cv2.putText(
    img,
    f"MODE : {mode_manager.get_mode()}",
    (20, 80),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.8,
    (0, 255, 255),
    2
)

    cv2.imshow("Smart Gesture Control", img)
    
    # --------------------------
    # Keyboard Mode Switching
    # --------------------------

    key = cv2.waitKey(1) & 0xFF

    if key == ord("1"):

        mode_manager.set_mode("MOUSE")

    elif key == ord("2"):

     mode_manager.set_mode("MEDIA")

    elif key == ord("3"):

        mode_manager.set_mode("PRESENTATION")

    elif key == ord("4"):

     mode_manager.set_mode("DRAW")

    if key == ord("q"):
     break
    
   
cap.release()
cv2.destroyAllWindows()