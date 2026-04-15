"""Copyright (C) 2026 Micah Schuster
This program is free software: you can redistribute it and/or modify it under the terms of the
GNU General Public License as published by the Free Software Foundation, either version 3 of the License,
or (at your option) any later version.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY;
without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
See the GNU General Public License for more details.

You should have received a copy of the GNU General Public License along with this program.
If not, see <http://www.gnu.org/licenses/>.
"""

from graphics import *
import time
import __main__

# ------------------------
# Internal State (hidden)
# ------------------------

_win = None
_width = 400
_height = 400
_bg = "white"
_fps = 60
_running = True
_dt = 0
_time = 0
_last_frame = None
__main__.dt = _dt
__main__.time = _time

#_shapes = {}          # id -> object
_shape_meta = {}      # id -> (type, params)

_shapes = []

_last_key = None
_mouse_pos = None

# ------------------------
# Keyboard Constants
# ------------------------

LEFT = "Left"
RIGHT = "Right"
UP = "Up"
DOWN = "Down"

SPACE = "space"
ENTER = "Return"
ESCAPE = "Escape"

A = "a"
D = "d"
W = "w"
S = "s"


# ------------------------
# Color Constants
# ------------------------
RED = "red"
GREEN = "green"
BLUE = "blue"
WHITE = "white"
BLACK = "black"


class _Shape:
    def __init__(self):
        self._obj = None

    def _draw(self):
        pass

    def _update(self):
        pass

    def setFill(self, color):
        self._obj.setFill(_normalize_color(color))

    def setOutline(self, color):
        self._obj.setOutline(_normalize_color(color))

class CircleShape(_Shape):
    def __init__(self, x, y, r, color):
        super().__init__()
        self.x = x
        self.y = y
        self.r = r
        self.color = color

        self._obj = Circle(Point(x, y), r)
        self._obj.setFill(_normalize_color(color))
        self._obj.draw(_win)

    def _update(self):
        # move only (no redraw)
        current_center = self._obj.getCenter()
        dx = self.x - current_center.getX()
        dy = self.y - current_center.getY()
        self._obj.move(dx, dy)

class RectShape(_Shape):
    def __init__(self, x, y, h, w, color=BLACK):
        super().__init__()
        self.x = x
        self.y = y
        self.h = h
        self.w = w

        self.color = color

        self._obj = Rectangle(Point(x,y),Point(x+w, y+h))
        self._obj.setFill(_normalize_color(color))
        self._obj.draw(_win)

    def _update(self):
        # move only (no redraw)
        current_center = self._obj.getCenter()
        dx = self.x - current_center.getX()
        dy = self.y - current_center.getY()
        self._obj.move(dx, dy)



# ------------------------
# Setup / Window
# ------------------------

def create_canvas(width=400, height=400, title="CS1 Graphics"):
    global _win, _width, _height
    _width = width
    _height = height
    _win = GraphWin(title, width, height, autoflush=False)
    set_background(_bg)

def set_fps(fps):
    global _fps
    _fps = fps

def set_background(color):
    global _bg
    _bg = color
    if _win:
        _win.setBackground(color)

def quit():
    global _running
    _running = False

    try:
        if _win:
            _win.close()
    except:
        pass

# ------------------------
# Input
# ------------------------

def _update_input():
    global _last_key, _mouse_pos, _running

    if not _win:
        return

    try:
        key = _win.checkKey()
        if key:
            _last_key = key

            # ESC exits program cleanly
            if key == ESCAPE:
                quit()

        mouse = _win.checkMouse()
        if mouse:
            _mouse_pos = (mouse.getX(), mouse.getY())

    except Exception:
        # Window was closed via X button
        quit()

def get_key():
    global _last_key
    key = _last_key
    _last_key = None
    return key

def get_mouse():
    return _mouse_pos

# ------------------------
# Time
# ------------------------

def get_dt():
    return _dt

def get_time():
    return _time

# ------------------------
# Color Utilities
# ------------------------

def rgb(r, g, b):
    """Convert (r,g,b) in 0–255 to a Tk color string"""
    return f"#{r:02x}{g:02x}{b:02x}"

def _normalize_color(color):
    if isinstance(color, tuple):
        return rgb(*color)
    return color


# ------------------------
# Public Drawing API
# ------------------------

def circle(x, y, r, color="black"):
    c = CircleShape(x, y, r, color)
    _shapes.append(c)
    return c

def rectangle(x, y, h, w, color="black"):
    c = RectShape(x, y, h, w, color)
    _shapes.append(c)
    return c


# ------------------------
# Main Loop
# ------------------------

def run():
    global _dt, _time, _last_frame

    if hasattr(__main__, "setup"):
        __main__.setup()

    _last_frame = time.time()

    while _running:
        now = time.time()

        # --- dt calculation ---
        _dt = now - _last_frame
        _last_frame = now

        _time += _dt
        __main__.dt = _dt
        __main__.time = _time

        #--- input ---
        _update_input()

        #--- update shapes ---
        for s in _shapes:
            s._update()

        #--- Student Draw ---
        try:
            if hasattr(__main__, "draw"):
                __main__.draw()
        except Exception:
            # If draw crashes, fail gracefully instead of killing students
            quit()

        try:
            if _win:
                _win.update()
        except Exception:
            quit()

        time.sleep(1 / _fps)
# final cleanup safety
    try:
        if _win:
            _win.close()
    except:
        pass