import os
import unittest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtGui import QColor, QImage
from PySide6.QtWidgets import QApplication

from pet import PetWindow
from pet_state import PetState


class PetStateTest(unittest.TestCase):
    def test_forms_and_flight_are_independent(self):
        pet = PetState()
        pet.toggle_form()
        self.assertTrue(pet.majin)
        self.assertFalse(pet.flying)
        pet.toggle_flight()
        self.assertTrue(pet.flying)
        pet.toggle_form()
        self.assertFalse(pet.majin)
        self.assertTrue(pet.flying)

    def test_pause_freezes_snack_and_anim_clock(self):
        pet = PetState()
        pet.snack()
        pet.tick(0.42)
        pet.toggle_pause()
        pet.tick(8)
        self.assertAlmostEqual(pet.snack_elapsed, 0.42)
        self.assertAlmostEqual(pet.elapsed, 0.42)
        pet.toggle_pause()
        pet.tick(2)
        self.assertIsNone(pet.snack_elapsed)
        self.assertAlmostEqual(pet.elapsed, 2.42)


class PetWindowTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])
        cls.app.setQuitOnLastWindowClosed(False)

    def setUp(self):
        self.pet = PetWindow(allow_tray=False)
        self.pet.show()
        self.app.processEvents()

    def tearDown(self):
        self.pet.close()
        self.pet.deleteLater()
        self.app.processEvents()

    def grab(self):
        return self.pet.grab().toImage().convertToFormat(QImage.Format.Format_ARGB32)

    def test_transparency_forms_and_snack_visually_change_canvas(self):
        scientist = self.grab()
        self.assertEqual(QColor.fromRgba(scientist.pixel(0, 0)).alpha(), 0)
        self.assertGreater(QColor.fromRgba(scientist.pixel(scientist.width() // 2, 65)).alpha(), 0)
        self.pet.form_action.trigger()
        self.assertIn("Majin", self.pet.button.text())
        majin = self.grab()
        self.assertNotEqual(scientist, majin)
        self.pet.feed()
        self.assertNotEqual(majin, self.grab())

    def test_controls_toggle_timer_and_restore_window(self):
        self.assertTrue(self.pet.timer.isActive())
        self.pet.pause_action.trigger()
        self.assertFalse(self.pet.timer.isActive())
        self.pet.pause_action.trigger()
        self.assertTrue(self.pet.timer.isActive())
        self.pet.hide_or_show()
        self.app.processEvents()
        self.assertTrue(self.pet.isMinimized())
        self.assertFalse(self.pet.timer.isActive())
        self.pet.hide_or_show()
        self.app.processEvents()
        self.assertFalse(self.pet.isMinimized())
        self.assertTrue(self.pet.timer.isActive())
        self.pet.flight_action.trigger()
        self.assertTrue(self.pet.state.flying)
        self.assertEqual(self.pet.flight_action.text(), "Land")


if __name__ == "__main__":
    unittest.main()
