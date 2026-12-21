"""Exporta fotogramas RGB a la salida estándar para FFmpeg."""
import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QImage, QPainter, QColor
from animation import Atlas, origin, pose
from motion import Pet, STEP

app = QApplication([])
atlas = Atlas()
p = Pet(800, 360, 3, seed=3)
p.x = 100
scene = QImage(800,400,QImage.Format.Format_RGB888)
for i in range(300):
    if i == 42:
        p.go(True)
    if i == 124:
        p.jump()
    if i == 170:
        p.enter('rest', 1.65)
    if i == 225:
        p.go(True)
    scene.fill(QColor('#142444'))
    painter = QPainter(scene)
    painter.fillRect(0,360,800,40,QColor('#0a1227'))
    painter.fillRect(0,360,800,1,QColor('#4b668d'))
    for j in range(4):
        painter.fillRect(333+j*38,371,18,18,QColor(70+j*20,125+j*15,225))
    key = pose(p)
    pix = atlas.image(key,3)
    x,y = origin(p,key,pix,360)
    painter.drawPixmap(x,y,pix)
    painter.end()
    sys.stdout.buffer.write(scene.constBits())
    for _ in range(4):
        p.tick(STEP)
