import os
os.environ['QT_QPA_PLATFORM'] = 'offscreen'
import unittest
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt, QPoint
from PySide6.QtTest import QTest
from main import Desktop
from motion import Pet, STEP
from animation import Atlas, origin, pose


class TestPet(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])
        cls.atlas = Atlas()

    def test_bounds_and_animation(self):
        seen = set()
        for scale in range(1,6):
            p = Pet(1280,720,scale,seed=scale)
            for i in range(36000):
                p.tick(STEP)
                self.assertTrue(p.left <= p.x <= p.right)
                self.assertTrue(0 <= p.h <= p.ceiling)
                if i%4:
                    continue
                key = pose(p)
                seen.add(key[0])
                pix = self.atlas.image(key, scale)
                x,y = origin(p,key,pix,720)
                self.assertTrue(0 <= x <= 1280-pix.width(), (key,x))
                self.assertTrue(0 <= y <= 720-pix.height(), (key,y))
                if not p.h:
                    self.assertEqual(y+pix.height(),720)
        self.assertLessEqual({'caminar','trotar','correr_maximo','frenar','empujar','bola_giro'},seen)

    def test_drag_and_drop(self):
        p = Pet(1920,1040)
        p.hold()
        p.place(-500,2000)
        p.fit(800,600,4)
        self.assertEqual(p.x,80)
        p.jump(drop=True)
        for _ in range(150):
            p.tick(STEP)
        self.assertEqual(p.h,0)
        self.assertEqual(p.state,'idle')

    def test_window(self):
        w = Desktop()
        w.show()
        self.app.processEvents()
        w.pause_action.trigger()
        self.assertTrue(w.paused)
        w.menu.actions()[1].trigger()
        self.assertFalse(w.paused)
        self.assertIn(w.pet.state, ('move','turn'))
        QTest.mouseClick(w,Qt.MouseButton.LeftButton,pos=w.rect().center())
        self.assertEqual(w.pet.state,'jump')
        QTest.mousePress(w,Qt.MouseButton.LeftButton,pos=w.rect().center())
        QTest.mouseMove(w,w.rect().center()-QPoint(0,30))
        self.assertEqual(w.pet.state,'held')
        QTest.mouseRelease(w,Qt.MouseButton.LeftButton,pos=w.rect().center())
        self.assertEqual(w.pet.state,'fall')
        w.close()
