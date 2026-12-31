from math import sin, cos, pi, sqrt
 
from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.graphics import Color, Ellipse, Line
from kivy.uix.widget import Widget
 
# state: (colour, spin speed, pulse strength)
STATES = {
    "idle": ((0.20, 0.85, 0.80), 0.25, 0.02),
    "listening": ((0.30, 0.95, 0.60), 0.50, 0.07),
    "thinking": ((0.65, 0.45, 1.00), 1.40, 0.03),
    "speaking": ((0.95, 0.40, 0.75), 0.70, 0.12),
}
 
 
def sphere_points(n):
    golden = pi * (3 - sqrt(5))
    pts = []
    for i in range(n):
        y = 1 - 2 * (i + 0.5) / n
        r = sqrt(1 - y * y)
        pts.append((cos(golden * i) * r, y, sin(golden * i) * r))
    return pts
 
 
class Orb(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.points = sphere_points(110)
        links = set()
        for i, p in enumerate(self.points):
            near = sorted(range(len(self.points)),
                          key=lambda j: sum((a - b) ** 2 for a, b in zip(p, self.points[j])))
            links.update(tuple(sorted((i, j))) for j in near[1:4])
        self.links = list(links)
        self.state = "idle"
        self.angle = 0
        self.t = 0
        Clock.schedule_interval(self.update, 1 / 30)
 
    def set_state(self, state):
        if state in STATES:
            self.state = state
 
    def update(self, dt):
        (r, g, b), speed, pulse = STATES[self.state]
        self.t += dt
        self.angle += speed * dt
        radius = min(self.width, self.height) * 0.38
        cx, cy = self.center
        ca, sa = cos(self.angle), sin(self.angle)
 
        screen = []
        for i, (x, y, z) in enumerate(self.points):
            x, z = x * ca - z * sa, x * sa + z * ca
            y, z = y * 0.92 - z * 0.39, y * 0.39 + z * 0.92
            k = radius * (1 + pulse * sin(self.t * 6 + i * 0.7))
            screen.append((cx + x * k, cy + y * k, (z + 1) / 2))
 
        self.canvas.clear()
        with self.canvas:
            # soft glow
            for n in range(8, 0, -1):
                Color(r, g, b, 0.025)
                s = radius * (0.25 + n * 0.16)
                Ellipse(pos=(cx - s, cy - s), size=(2 * s, 2 * s))
            # lattice
            for i, j in self.links:
                x1, y1, d1 = screen[i]
                x2, y2, d2 = screen[j]
                Color(r, g, b, 0.08 + 0.45 * (d1 + d2) / 2)
                Line(points=[x1, y1, x2, y2], width=1)
            # nodes
            for x, y, d in screen:
                Color(0.85, 1, 1, 0.2 + 0.8 * d)
                s = 2 + 5 * d
                Ellipse(pos=(x - s / 2, y - s / 2), size=(s, s))
            # hexagon core
            for n, scale in enumerate((0.30, 0.20)):
                Color(r, g, b, 0.9)
                Line(circle=(cx, cy, radius * scale, 0, 360, 6), width=2 - n * 0.5)
 
 
class OrbDemo(App):
    def build(self):
        Window.clearcolor = (0.015, 0.025, 0.07, 1)
        orb = Orb()
        names = list(STATES)
 
        def next_state(widget, touch):
            orb.set_state(names[(names.index(orb.state) + 1) % len(names)])
 
        orb.bind(on_touch_down=next_state)
        return orb
 
 
if __name__ == "__main__":
    OrbDemo().run()
 
