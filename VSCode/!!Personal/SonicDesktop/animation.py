"""Los índices de los clips empiezan en 1, igual que los nombres de los PNG."""
from pathlib import Path
from PySide6.QtGui import QPixmap, QTransform
from PySide6.QtCore import Qt

ROOT = Path(__file__).resolve().parent / 'sonic_sprites'
CLIPS = dict(reposo_espera=12, agacharse=3, mirar_arriba=2, tumbado=3,
             caminar=6, trotar=8, correr_remolino=4, correr_maximo=4,
             frenar=3, giro_quieto=3, bola_giro=6, empujar=4,
             colgado=2, pulgar=3, victoria=6, salto_pose=1)


def pose(p):
    t, s, face = p.age, p.state, p.direction
    if s == 'move':
        if p.speed < 185:
            return 'caminar', 1+int(p.stride/4.3)%6, face
        if p.speed < 390:
            return 'trotar', 1+int(p.stride/5.6)%8, face
        return ('correr_remolino' if p.speed < 620 else 'correr_maximo',
                1+int(p.stride/9)%4, face)
    if s == 'brake':
        return 'frenar', min(3, 1+int(t*13)), -face
    if s == 'turn':
        return 'giro_quieto', (3, 2, 1, 2, 3)[min(4, int(t/.048))], face if t < .12 else -face
    if s == 'jump':
        n = int(t*22)
        return 'bola_giro', n+1 if n < 4 else 5+n%2, face
    if s == 'held':
        return 'colgado', 1+int(t*4)%2, face
    if s == 'fall':
        return 'salto_pose', 1, face
    if s == 'land':
        return 'agacharse', (1, 2, 3, 1)[min(3, int(t*25))], face
    if s == 'push':
        return 'empujar', 1+int(t*9)%4, face
    edge = min(t, p.duration-t)
    if s == 'rest':
        if edge < .14:
            return 'agacharse', 1+int(edge*14), face
        return 'tumbado', min(3, 1+int((edge-.14)*12)), face
    if s == 'look':
        return 'mirar_arriba', 1 if edge < .09 else 2, face
    if s == 'hello':
        return 'pulgar', 1 if edge < .12 else 2+int(t*6)%2, face
    if s == 'victory':
        return 'victoria', min(6, 1+int(t*10)), face
    if t < 1.1:
        return 'reposo_espera', 1, face
    n = int((t-1.1)*8)
    return 'reposo_espera', 2+n if n < 10 else (11, 12, 11, 10)[n%4], face


class Atlas:
    def __init__(self):
        self.source = {}
        for clip, count in CLIPS.items():
            for n in range(1, count+1):
                path = ROOT / clip / f'{clip}_{n:02}.png'
                pix = QPixmap(str(path))
                if pix.isNull():
                    raise ValueError(f'No se pudo cargar {path}')
                self.source[clip,n] = pix
        self.cache = {}

    def image(self, key, scale):
        clip, n, face = key
        if (key, scale) not in self.cache:
            pix = self.source[clip,n]
            if face == -1:
                pix = pix.transformed(QTransform().scale(-1, 1))
            self.cache[key, scale] = pix.scaled(pix.size()*scale,
                Qt.AspectRatioMode.IgnoreAspectRatio, Qt.TransformationMode.FastTransformation)
        return self.cache[key,scale]


def origin(p, key, pix, floor):
    # Suelas alineadas. En el giro aéreo se fija el centro de la bola.
    x = p.x - pix.width()/2
    y = floor - p.h - pix.height()
    if key[0] == 'bola_giro':
        y += (pix.height()-30*p.scale)/2
    if key[0] == 'empujar':
        x += p.direction*(20*p.scale-pix.width()/2)
    return round(x), round(y)
