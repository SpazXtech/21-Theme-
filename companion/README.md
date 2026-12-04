# Android 21 Desktop Pet

A small, unofficial fan-made desktop companion for KDE Plasma on Parrot OS. The Scientist and Majin forms use original vector drawings rendered by Qt. No downloaded artwork, network access, file scanning, or desktop integration is required to run it.

## Run on Parrot

In Konsole, change into the directory that contains `pet.py`, then run:

```bash
python3 -c 'from PySide6.QtWidgets import QApplication; print("PySide6 is ready")'
python3 pet.py
```

Python 3.10+ and PySide6 are required. If PySide6 isn't already installed, you can install the Qt essentials into a local virtual environment rather than changing system Python:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install PySide6-Essentials
.venv/bin/python pet.py
```

No root access is needed to run the companion. The optional dependency install requires network access.

## Controls

Click the form label, or right-click the character, to open the menu.

- **Switch to Majin / Scientist:** change forms.
- **Fly / Land:** animate higher and farther within the same window; the pet does not move itself between windows.
- **Feed a pretend folder:** watch the pet eat a drawn icon. It cannot read, move, or delete your real files or shortcuts.
- **Pause / Resume:** stop or restart the animation.
- **Hide / Show:** use the KDE tray icon to bring the pet back. If a tray is unavailable it minimizes to the taskbar instead.
- **Quit:** close the companion. It does not auto-start.
- **Move:** drag the character area. The app requests a compositor-managed move. If your compositor declines it, try KDE’s normal window move shortcut.

The pet looks toward your pointer while it is over the character window. It does not track your cursor elsewhere. The window has a transparent background, but the transparent portions are not click-through.

## Verify

Run the smoke tests without a desktop session:

```bash
QT_QPA_PLATFORM=offscreen python3 -m unittest -v
```

The tests check form switching, a rendered snack, transparency, pause/resume, flight controls, and minimize/restore. Live drag, always-on-top handling, and the KDE tray are compositor features and still need a real Plasma Wayland check. To check manually: drag the pet, switch forms, fly and feed it a folder, then hide and restore it from the tray.

Android 21 and Dragon Ball belong to their respective rights holders. This fan project is not affiliated with or endorsed by them.
