import cv2
import numpy as np
import time


class DrawingController:

    def __init__(self):

        # -----------------------
        # Canvas
        # -----------------------
        self.canvas = None

        # Previous Drawing Point
        self.previous_x = 0
        self.previous_y = 0

        # -----------------------
        # Brush
        # -----------------------
        self.brush_color = (255, 0, 255)
        self.current_color_name = "Purple"

        self.brush_thickness = 5

        self.min_brush = 3
        self.max_brush = 30

        self.eraser_thickness = 40

        # -----------------------
        # Drawing State
        # -----------------------
        self.is_drawing = False

        self.missed_frames = 0
        self.max_missed_frames = 5

        # ============================================
        # Toolbar
        # ============================================

        self.toolbar_height = 75

        self.button_size = 45

        self.button_gap = 8

        self.toolbar = [

            {
                "id":"RED",
                "type":"color",
                "color":(0,0,255)
            },

            {
                "id":"GREEN",
                "type":"color",
                "color":(0,255,0)
            },

            {
                "id":"BLUE",
                "type":"color",
                "color":(255,0,0)
            },

            {
                "id":"YELLOW",
                "type":"color",
                "color":(0,255,255)
            },

            {
                "id":"PURPLE",
                "type":"color",
                "color":(255,0,255)
            },

            {
                "id":"-",
                "type":"brush_down"
            },

            {
                "id":"SIZE",
                "type":"display"
            },

            {
                "id":"+",
                "type":"brush_up"
            },

            {
                "id":"ER",
                "type":"eraser"
            },

            {
                "id":"CLR",
                "type":"clear"
            },

            {
                "id":"SV",
                "type":"save"
            }

        ]

        # -----------------------
        # Hover
        # -----------------------
        self.hover_index=None

        self.hover_start=0

    # ============================================
    # Canvas
    # ============================================

    def create_canvas(self, width, height):

        if self.canvas is None:

            self.canvas = np.zeros(
                (height, width, 3),
                dtype=np.uint8
            )

    # ============================================
    # Draw
    # ============================================

    def draw(self, x, y):

        self.is_drawing = True

        self.missed_frames = 0

        if self.previous_x == 0 and self.previous_y == 0:

            self.previous_x = x
            self.previous_y = y

        cv2.line(
            self.canvas,
            (self.previous_x, self.previous_y),
            (x, y),
            self.brush_color,
            self.brush_thickness
        )

        self.previous_x = x
        self.previous_y = y

    # ============================================
    # Stop Drawing
    # ============================================

    def stop_drawing(self):

        self.missed_frames += 1

        if self.missed_frames > self.max_missed_frames:

            self.previous_x = 0
            self.previous_y = 0

            self.is_drawing = False

    # ============================================
    # Canvas Output
    # ============================================

    def show_canvas(self):

        return self.canvas
    
    # ============================================
    # Color
    # ============================================

    def set_color(self, color, name):

        self.brush_color = color
        self.current_color_name = name

    def get_current_color(self):

        return self.current_color_name

    # ============================================
    # Brush Size
    # ============================================

    def increase_brush(self):

        if self.brush_thickness < self.max_brush:

            self.brush_thickness += 1

    def decrease_brush(self):

        if self.brush_thickness > self.min_brush:

            self.brush_thickness -= 1

    # ============================================
    # Eraser
    # ============================================

    def enable_eraser(self):

        self.brush_color = (0, 0, 0)

        self.current_color_name = "Eraser"

        self.brush_thickness = self.eraser_thickness

    # ============================================
    # Clear Canvas
    # ============================================

    def clear_canvas(self):

        if self.canvas is not None:

            self.canvas[:] = 0

    # ============================================
    # Save Drawing
    # ============================================

    def save_canvas(self):

        if self.canvas is None:

            return

        filename = time.strftime(
            "Drawing_%Y%m%d_%H%M%S.png"
        )

        cv2.imwrite(
            filename,
            self.canvas
        )

        print(f"Saved : {filename}")

    # ============================================
    # Toolbar
    # ============================================

    def draw_toolbar(self, img):

        h, w, _ = img.shape

        total_width = (

            len(self.toolbar) * self.button_size +

            (len(self.toolbar)-1) * self.button_gap

        )

        start_x = (w-total_width)//2

        y = 10

        self.button_positions = []

        for tool in self.toolbar:

            x1 = start_x

            y1 = y

            x2 = x1+self.button_size

            y2 = y1+self.button_size

            self.button_positions.append(

                (x1,y1,x2,y2)

            )

            if tool["type"]=="color":

                cv2.rectangle(

                    img,

                    (x1,y1),

                    (x2,y2),

                    tool["color"],

                    cv2.FILLED

                )

            else:

                cv2.rectangle(

                    img,

                    (x1,y1),

                    (x2,y2),

                    (210,210,210),

                    cv2.FILLED

                )

            cv2.rectangle(

                img,

                (x1,y1),

                (x2,y2),

                (60,60,60),

                2

            )

            if tool["id"]=="SIZE":

                text=str(self.brush_thickness)

            else:

                text=tool["id"]

            cv2.putText(

                img,

                text,

                (x1+8,y1+30),

                cv2.FONT_HERSHEY_SIMPLEX,

                0.55,

                (0,0,0),

                2

            )

            start_x += self.button_size+self.button_gap

    # ============================================
    # Toolbar Action
    # ============================================

    def get_hovered_button(self,x,y):

        for i,pos in enumerate(

            self.button_positions

        ):

            x1,y1,x2,y2 = pos

            if x1<x<x2 and y1<y<y2:

                return i

        return None
    
    def draw_hover(self,img,index):

        if index is None:

            return

        x1,y1,x2,y2 = self.button_positions[index]

        cv2.rectangle(

            img,

            (x1,y1),

            (x2,y2),

            (0,255,0),

            3

        )
    
    def update_hover(self, index):

        current_time = time.time()

        if index is None:

            self.hover_index = None
            self.hover_start = 0

            return None

        if self.hover_index != index:

            self.hover_index = index
            self.hover_start = current_time

            return None

        if current_time - self.hover_start >= 0.5:

            self.hover_start = current_time

            return self.toolbar[index]["type"]

        return None