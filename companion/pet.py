#!/usr/bin/env python3
"""Android 21 desktop pet. All animation stays inside the companion window."""

import math
import sys
import time

from PySide6.QtCore import QEvent, QPointF, QRectF, Qt, QTimer
from PySide6.QtGui import QColor, QIcon, QPainter, QPainterPath, QPen, QPixmap
from PySide6.QtWidgets import (
    QApplication, QMenu, QSystemTrayIcon,
    QToolButton, QVBoxLayout, QWidget,
)

from pet_state import PetState


def ellipse(p, x, y, w, h, color, stroke=None, width=2):
    p.setBrush(QColor(color))
    p.setPen(QPen(QColor(stroke), width) if stroke else Qt.PenStyle.NoPen)
    p.drawEllipse(QRectF(x, y, w, h))


def shape(p, color, stroke, commands, width=2.5):
    path = QPainterPath()
    for kind, *xy in commands:
        {"M": path.moveTo, "L": path.lineTo, "C": path.cubicTo}[kind](*xy)
    path.closeSubpath()
    p.setBrush(QColor(color))
    p.setPen(QPen(QColor(stroke), width, Qt.PenStyle.SolidLine,
                 Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
    p.drawPath(path)


def line(p, x1, y1, x2, y2, color, width):
    p.setPen(QPen(QColor(color), width, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
    p.drawLine(QPointF(x1, y1), QPointF(x2, y2))


def star(p, x, y, radius, color):
    points = [
        (x + math.cos(math.pi * k / 4) * (radius if k % 2 == 0 else radius * 0.27),
         y + math.sin(math.pi * k / 4) * (radius if k % 2 == 0 else radius * 0.27))
        for k in range(8)
    ]
    shape(p, color, color, [("M" if i == 0 else "L", *point) for i, point in enumerate(points)], 0.4)


def draw_character(p, majin, gaze=0, blink=False, eating=False, tail_angle=0):
    outline = "#28102d"
    hair = "#f1c8f2" if majin else "#a45452"
    shade = "#c28bd7" if majin else "#693749"
    highlight = "#fff0fb" if majin else "#e89679"
    skin = "#f49bcc" if majin else "#ffd1bc"
    skin_shade = "#d975ae" if majin else "#eb9d93"
    tip = "#ffd071"

    shape(p, shade, outline, [("M", -40, -39), ("C", -61, -9, -62, 37, -43, 59),
                         ("L", -18, 48), ("L", 30, 48), ("L", 55, 58),
                         ("C", 70, 28, 62, -18, 41, -41)])
    if majin:
        p.save()
        p.translate(29, 38)
        p.rotate(tail_angle)
        shape(p, skin_shade, outline, [("M", 0, 8), ("C", 42, 11, 68, -3, 64, -24),
                                  ("C", 62, -39, 53, -38, 53, -26),
                                  ("C", 55, -11, 26, -4, 0, -5)])
        p.restore()

    # Boots, gloves and the form-specific silhouette.
    ellipse(p, -29, 57, 26, 15, tip if majin else "#55305c", outline)
    ellipse(p, 4, 57, 26, 15, tip if majin else "#55305c", outline)
    ellipse(p, -52, 32, 28, 17, skin if majin else "#fff3f9", outline)
    ellipse(p, 24, 32, 28, 17, skin if majin else "#fff3f9", outline)
    if majin:
        shape(p, "#fff7fb", outline, [("M", -22, 37), ("L", 22, 37),
                ("C", 36, 48, 31, 63, 21, 65), ("L", 5, 64), ("L", 0, 58),
                ("L", -5, 64), ("L", -21, 65), ("C", -31, 63, -36, 48, -22, 37)])
        shape(p, "#3d1d56", outline, [("M", -25, 21), ("L", 25, 21),
                ("L", 25, 40), ("L", -25, 40)])
        ellipse(p, -6, 34, 12, 10, tip, outline, 1)
    else:
        shape(p, "#ffeff9", outline, [("M", -20, 19), ("L", 20, 19),
                ("C", 35, 25, 38, 46, 33, 63), ("L", -33, 63),
                ("C", -38, 46, -35, 25, -20, 19)])
        shape(p, "#643778", outline, [("M", -12, 24), ("L", 12, 24),
                ("L", 8, 57), ("L", -8, 57)], 1.2)
        line(p, -19, 38, -28, 47, "#dcadce", 2)
        line(p, 19, 38, 28, 47, "#dcadce", 2)

    ellipse(p, -51, -9, 16, 22, skin_shade, outline)
    ellipse(p, 35, -9, 16, 22, skin_shade, outline)
    ellipse(p, -43, -42, 86, 74, skin, outline, 2.7)
    shape(p, hair, outline, [("M", -48, -4), ("C", -58, -25, -41, -57, -11, -59),
             ("C", 6, -71, 43, -57, 48, -33), ("C", 54, -24, 51, -8, 45, 2),
             ("L", 33, -15), ("C", 25, -21, 15, -34, 11, -40),
             ("C", 3, -23, -23, -16, -37, -18), ("L", -43, 9)])
    shape(p, highlight, hair, [("M", -41, -25), ("C", -35, -46, -18, -52, -7, -51),
             ("C", -15, -46, -24, -39, -41, -25)], 0.9)
    shape(p, shade, outline, [("M", 21, -48), ("C", 49, -43, 50, -17, 44, 8),
             ("L", 35, -8), ("C", 37, -23, 30, -40, 21, -48)], 1.1)

    eye_dark = "#35162f"
    for x in (-17, 17):
        if blink:
            line(p, x - 6, 1, x + 6, 1, eye_dark, 2.8)
        else:
            ellipse(p, x - 7, -7, 14, 15, "#402041" if majin else "#fff8fb", eye_dark, 1.5)
            ellipse(p, x - 3 + gaze, -6, 6, 12, "#ffd16b" if majin else "#61bfbd", eye_dark, 1.1)
            ellipse(p, x - 1 + gaze, -4, 2.5, 3.5, "#fff8fb")

    if not majin:
        p.setBrush(Qt.BrushStyle.NoBrush)
        p.setPen(QPen(QColor("#69395c"), 1.6))
        p.drawRoundedRect(QRectF(-28, -10, 22, 20), 5, 5)
        p.drawRoundedRect(QRectF(6, -10, 22, 20), 5, 5)
        line(p, -6, -1, 6, -1, "#69395c", 1.6)
    else:
        ellipse(p, -49, 8, 7, 11, tip, outline, 1.3)
        ellipse(p, 42, 8, 7, 11, tip, outline, 1.3)

    ellipse(p, -30, 10, 13, 5, skin_shade)
    ellipse(p, 17, 10, 13, 5, skin_shade)
    if eating:
        ellipse(p, -6, 13, 12, 14, "#582647", outline, 1)
        ellipse(p, -3, 21, 6, 3, "#f491b9")
    else:
        shape(p, "#aa5374", "#aa5374", [("M", -5, 16), ("C", -1, 21, 3, 21, 6, 16),
                                        ("C", 1, 18, -1, 18, -5, 16)], 1)


class PetCanvas(QWidget):
    def __init__(self, state, owner):
        super().__init__(owner)
        self.state = state
        self.owner = owner
        self.gaze = 0.0
        self.target_gaze = 0.0
        self.hover = False
        self.last_tick = time.monotonic()
        self.setMouseTracking(True)
        self.setMinimumSize(222, 187)
        self.setToolTip("Drag to move with KDE. Right-click for controls.")

    def frame(self):
        now = time.monotonic()
        delta = min(now - self.last_tick, 0.1)
        self.last_tick = now
        if not self.state.paused:
            self.state.tick(delta)
            self.gaze += (self.target_gaze - self.gaze) * 0.25
            self.update()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        p.translate(self.width() / 2, self.height() / 2 + 2)
        t = self.state.elapsed
        bob = math.sin(t * 3.4) * (19 if self.state.flying else 5)
        sway = math.sin(t * 2.1) * (22 if self.state.flying else 3)
        paint_shadow = "#48223b67" if self.state.majin else "#48272f54"
        ellipse(p, -34, 73, 68, 8, paint_shadow)
        if self.state.flying:
            for k in range(4):
                x = math.sin(t * 2.1 - 0.2 * k) * 22
                star(p, x - 43 + 17 * k, 62 + math.sin(t * 4 + k) * 6,
                     3 + (k % 2) * 2, "#ea96f2")
        p.save()
        p.translate(sway, bob)
        blink = t % 4.1 > 3.94
        snack = self.state.snack_elapsed
        draw_character(p, self.state.majin, self.gaze, blink, snack is not None, math.sin(t * 3) * 8)
        if self.hover:
            star(p, 62, -34 + math.sin(t * 5) * 4, 8, "#ffd071")
        if snack is not None:
            if snack < 0.72:
                # This is a painted pretend folder; it never maps to an OS object.
                f = snack / 0.72
                x, y = (1 - f) * 72, 43 - 24 * f
                shape(p, "#ffd272", "#5f304c", [("M", x - 10, y + 8), ("L", x - 10, y - 6),
                    ("L", x - 3, y - 6), ("L", x, y - 2), ("L", x + 10, y - 2),
                    ("L", x + 9, y + 8)], 1.6)
            else:
                progress = (snack - 0.72) / 0.73
                for k in range(6):
                    angle = k * math.tau / 6
                    radius = 8 + progress * 18
                    star(p, math.cos(angle) * radius, 20 + math.sin(angle) * radius,
                         5 * (1 - progress) + 1, "#ffd071" if k % 2 else "#f2a4ec")
        p.restore()
        p.end()

    def mouseMoveEvent(self, event):
        self.hover = True
        self.target_gaze = max(-2, min(2, (event.position().x() - self.width() / 2) / 32))
        self.update()

    def leaveEvent(self, event):
        self.hover = False
        self.target_gaze = 0
        self.update()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            handle = self.owner.windowHandle()
            if handle is not None and handle.startSystemMove():
                event.accept()
                return
        super().mousePressEvent(event)


class PetWindow(QWidget):
    def __init__(self, allow_tray=True, animate=True):
        super().__init__(None, Qt.WindowType.Window | Qt.WindowType.FramelessWindowHint |
                         Qt.WindowType.WindowStaysOnTopHint)
        self.setWindowTitle("Android 21 Desktop Pet")
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.state = PetState()
        self.canvas = PetCanvas(self.state, self)
        self.menu = QMenu(self)
        self.form_action = self.menu.addAction("Switch to Majin", self.change_form)
        self.flight_action = self.menu.addAction("Fly", self.change_flight)
        self.menu.addAction("Feed a pretend folder", self.feed)
        self.pause_action = self.menu.addAction("Pause", self.change_pause)
        self.menu.addSeparator()
        self.hide_action = self.menu.addAction("Hide / Show", self.hide_or_show)
        self.menu.addAction("Quit", QApplication.instance().quit)
        self.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.customContextMenuRequested.connect(lambda point: self.menu.popup(self.mapToGlobal(point)))
        self.canvas.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.canvas.customContextMenuRequested.connect(
            lambda point: self.menu.popup(self.canvas.mapToGlobal(point))
        )

        layout = QVBoxLayout(self)
        layout.setContentsMargins(6, 0, 6, 6)
        layout.setSpacing(0)
        layout.addWidget(self.canvas)
        self.button = QToolButton(self)
        self.button.setText("Android 21  ·  Scientist")
        self.button.setToolTip("Open companion controls")
        self.button.setPopupMode(QToolButton.ToolButtonPopupMode.InstantPopup)
        self.button.setMenu(self.menu)
        self.button.setStyleSheet("""
            QToolButton {
                background: #301b40; border: 1px solid #b66bb9; border-radius: 9px;
                color: #fff0fc; padding: 5px 22px 5px 10px;
            }
            QToolButton:hover, QToolButton:focus { background: #5a2c68; }
        """)
        layout.addWidget(self.button, alignment=Qt.AlignmentFlag.AlignHCenter)
        self.resize(234, 218)
        self.tray = None
        self.refresh_icon()
        if allow_tray and QSystemTrayIcon.isSystemTrayAvailable():
            self.tray = QSystemTrayIcon(self.windowIcon(), self)
            self.tray.setToolTip("Android 21 Desktop Pet")
            self.tray.setContextMenu(self.menu)
            self.tray.activated.connect(self.tray_activate)
            self.tray.show()
        self._run_animation = animate
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.canvas.frame)

    def refresh_icon(self):
        badge = QPixmap(72, 72)
        badge.fill(Qt.GlobalColor.transparent)
        p = QPainter(badge)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        p.translate(36, 35)
        p.scale(0.43, 0.43)
        draw_character(p, self.state.majin)
        p.end()
        icon = QIcon(badge)
        self.setWindowIcon(icon)
        if self.tray is not None:
            self.tray.setIcon(icon)

    def change_form(self):
        self.state.toggle_form()
        self.form_action.setText("Switch to Scientist" if self.state.majin else "Switch to Majin")
        self.button.setText("Android 21  ·  " + ("Majin" if self.state.majin else "Scientist"))
        self.refresh_icon()
        self.canvas.update()

    def change_flight(self):
        self.state.toggle_flight()
        self.flight_action.setText("Land" if self.state.flying else "Fly")
        self.canvas.update()

    def feed(self):
        self.state.snack()
        self.canvas.update()

    def change_pause(self):
        self.state.toggle_pause()
        self.pause_action.setText("Resume" if self.state.paused else "Pause")
        self.update_timer()
        self.canvas.update()

    def hide_or_show(self):
        if self.isMinimized():
            self.showNormal()
        elif self.isVisible():
            if self.tray is not None and self.tray.isVisible():
                self.hide()
            else:
                self.showMinimized()
        else:
            self.show()
        if self.isVisible() and not self.isMinimized():
            self.raise_()

    def tray_activate(self, reason):
        if reason == QSystemTrayIcon.ActivationReason.Trigger:
            self.hide_or_show()

    def hideEvent(self, event):
        self.timer.stop()
        super().hideEvent(event)

    def update_timer(self):
        if self._run_animation and self.isVisible() and not self.isMinimized() and not self.state.paused:
            if not self.timer.isActive():
                self.canvas.last_tick = time.monotonic()
                self.timer.start(40)
        else:
            self.timer.stop()

    def showEvent(self, event):
        self.update_timer()
        super().showEvent(event)

    def changeEvent(self, event):
        if event.type() == QEvent.Type.WindowStateChange and hasattr(self, "timer"):
            self.update_timer()
        super().changeEvent(event)


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("Android 21 Desktop Pet")
    pet = PetWindow()
    pet.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
