import pyautogui
import numpy as np
import time


class MouseController:

    def __init__(self, screen_width, screen_height):

        self.screen_width = screen_width
        self.screen_height = screen_height

        self.previous_x = 0
        self.previous_y = 0

        self.current_x = 0
        self.current_y = 0

        self.smoothening = 4
        self.control_margin = 120

        self.last_left_click = 0
        self.last_right_click = 0
        self.last_double_click = 0

        self.click_delay = 0.5

    def move_cursor(self, x, y, frame_width, frame_height):

        screen_x = np.interp(
            x,
            (self.control_margin, frame_width - self.control_margin),
            (self.screen_width ,0)
        )

        screen_y = np.interp(
            y,
            (self.control_margin, frame_height - self.control_margin),
            (0, self.screen_height)
        )

        self.current_x = self.previous_x + (
            screen_x - self.previous_x
        ) / self.smoothening

        self.current_y = self.previous_y + (
            screen_y - self.previous_y
        ) / self.smoothening

        pyautogui.moveTo(
            int(self.current_x),
            int(self.current_y)
        )

        self.previous_x = self.current_x
        self.previous_y = self.current_y

    def left_click(self):

        current = time.time()

        if current - self.last_left_click > self.click_delay:

            pyautogui.click()

            self.last_left_click = current

    def right_click(self):

        current = time.time()

        if current - self.last_right_click > self.click_delay:

            pyautogui.click(button="right")

            self.last_right_click = current

    def double_click(self):

        current = time.time()

        if current - self.last_double_click > self.click_delay:

            pyautogui.doubleClick()

            self.last_double_click = current
            
    def scroll(self, direction):

        if direction == "UP":

            pyautogui.scroll(350)

        elif direction == "DOWN":

            pyautogui.scroll(-350)