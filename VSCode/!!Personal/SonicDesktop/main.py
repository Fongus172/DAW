"""Mascota de escritorio. Ejecutar con el entorno indicado en README.md."""
import sys
from time import perf_counter

from PySide6.QtCore import QPoint, QSettings, QTimer, Qt
from PySide6.QtGui import QGuiApplication, QIcon, QPainter
from PySide6.QtWidgets import QApplication, QMenu, QSystemTrayIcon, QWidget

from animation import Atlas, origin, pose
from motion import Pet, STEP

W = Qt.WindowType
B = Qt.MouseButton


class Desktop(QWidget):
    def __init__(self):
        super().__init__(None, W.Tool | W.FramelessWindowHint |
                         W.WindowStaysOnTopHint | W.WindowDoesNotAcceptFocus)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
        self.setWindowTitle('Sonic Desktop')
        self.setCursor(Qt.CursorShape.OpenHandCursor)
        self.settings = QSettings('Fongus172', 'SonicDesktop')
        self.atlas = Atlas()
        self.area = QGuiApplication.primaryScreen().availableGeometry()
        scale = self.settings.value('scale', 3, type=int)
        self.pet = Pet(self.area.width(), self.area.height(), scale if scale in range(1,6) else 3)
        self.pressed = None
        self.dragging = False
        self.paused = False
        self.last_key = None
        self.frame = None
        self.accum = 0.
        self.last = perf_counter()
        self.menu = QMenu()
        self.menu.setTitle('Sonic Desktop')
        for title, action in [('Saltar', 'jump'), ('Correr a tope', 'dash'),
                              ('Saludar', 'hello'), ('Tumbarse', 'rest')]:
            self.menu.addAction(title, lambda checked=False, a=action: self.command(a))
        self.menu.addSeparator()
        self.pause_action = self.menu.addAction('Pausar', self.pause)
        sizes = self.menu.addMenu('Tamaño')
        self.options = []
        for n in range(1,6):
            item = sizes.addAction(f'×{n}   ({38*n} px)', lambda checked=False, k=n: self.resize_pet(k))
            item.setCheckable(True)
            self.options.append(item)
        self.tray = QSystemTrayIcon(QIcon(self.atlas.source['reposo_espera', 1]), self)
        self.tray.setToolTip('Sonic Desktop')
        if QSystemTrayIcon.isSystemTrayAvailable():
            self.pass_action = self.menu.addAction('Dejar pasar los clics')
            self.pass_action.setCheckable(True)
            self.pass_action.toggled.connect(self.pass_clicks)
            self.tray.setContextMenu(self.menu)
            self.tray.show()
        self.menu.addSeparator()
        self.menu.addAction('Salir', QApplication.quit)
        self.resize_pet(self.pet.scale, save=False)
        self.timer = QTimer(self)
        self.timer.setTimerType(Qt.TimerType.PreciseTimer)
        self.timer.timeout.connect(self.update_pet)
        self.timer.start(16)
        self.monitor = QTimer(self)
        self.monitor.timeout.connect(self.check_area)
        self.monitor.start(500)

    def pass_clicks(self, enabled):
        self.setWindowFlag(W.WindowTransparentForInput, enabled)
        self.show()
        self.render_pet()

    def check_area(self):
        screen = QGuiApplication.primaryScreen()
        if screen and self.area != screen.availableGeometry():
            self.area = screen.availableGeometry()
            self.resize_pet(self.pet.scale, save=False)

    def resize_pet(self, scale, save=True):
        self.pet.fit(self.area.width(), self.area.height(), scale)
        self.setFixedSize(40*scale, 44*scale)
        for i, item in enumerate(self.options, 1):
            item.setChecked(i == scale)
        if save:
            self.settings.setValue('scale', scale)
        self.last_key = None
        self.render_pet()

    def pause(self):
        self.paused = not self.paused
        self.pause_action.setText('Reanudar' if self.paused else 'Pausar')
        if self.paused:
            self.timer.stop()
        else:
            self.last = perf_counter()
            self.timer.start()

    def command(self, action):
        if self.paused:
            self.pause()
        p = self.pet
        if p.h > 0:
            return
        if action == 'jump':
            p.jump()
        else:
            p.speed = 0
            if action == 'dash':
                p.go(True)
            else:
                p.enter(action, 2.2)

    def update_pet(self):
        now = perf_counter()
        elapsed, self.last = min(.08, now-self.last), now
        if self.menu.isVisible() or self.pressed is not None:
            return
        self.accum += elapsed
        while self.accum >= STEP:
            self.pet.tick(STEP)
            self.accum -= STEP
        self.render_pet()

    def render_pet(self):
        p = self.pet
        key = pose(p)
        pix = self.atlas.image(key, p.scale)
        x, y = origin(p, key, pix, self.area.height())
        wx = round(p.x)-self.width()//2
        wy = round(self.area.height()-p.h)-self.height()
        pos = self.area.topLeft() + QPoint(wx, wy)
        offset = QPoint(x-wx, y-wy)
        if self.pos() != pos:
            self.move(pos)
        if self.last_key != key or self.offset != offset:
            self.frame, self.offset, self.last_key = pix, offset, key
            self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_Source)
        painter.fillRect(self.rect(), Qt.GlobalColor.transparent)
        if self.frame:
            painter.drawPixmap(self.offset, self.frame)
        painter.end()

    def mousePressEvent(self, event):
        point = event.globalPosition().toPoint()
        if event.button() == B.RightButton:
            if self.pressed is None:
                self.menu.popup(point)
        elif event.button() == B.LeftButton:
            self.pressed = point
            self.start = self.pet.x, self.pet.h

    def mouseMoveEvent(self, event):
        if self.pressed is None:
            return
        delta = event.globalPosition().toPoint() - self.pressed
        if not self.dragging and delta.manhattanLength() >= QApplication.startDragDistance():
            self.dragging = True
            self.pet.hold()
            self.setCursor(Qt.CursorShape.ClosedHandCursor)
        if self.dragging:
            self.pet.place(self.start[0]+delta.x(), self.start[1]-delta.y())
            self.render_pet()

    def mouseReleaseEvent(self, event):
        if event.button() != B.LeftButton or self.pressed is None:
            return
        self.pressed = None
        if self.dragging:
            self.dragging = False
            self.setCursor(Qt.CursorShape.OpenHandCursor)
            self.pet.jump(drop=True)
            if self.paused:
                self.pause()
        else:
            self.command('jump')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    window = Desktop()
    window.show()
    sys.exit(app.exec())
