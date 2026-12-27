"""Apply the approved 0.3.0 visual identity to the extracted 0.2.0 source archive."""
from __future__ import annotations

from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent


def replace_once(path: str, old: str, new: str) -> None:
    target = ROOT / path
    text = target.read_text(encoding="utf-8")
    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"Expected exactly one match in {path}, got {count}: {old[:90]!r}")
    target.write_text(text.replace(old, new), encoding="utf-8")


def replace_all(path: str, old: str, new: str) -> None:
    target = ROOT / path
    text = target.read_text(encoding="utf-8")
    count = text.count(old)
    if count < 1:
        raise RuntimeError(f"Expected at least one match in {path}: {old[:90]!r}")
    target.write_text(text.replace(old, new), encoding="utf-8")


def replace_section(path: str, start: str, end: str, replacement: str) -> None:
    target = ROOT / path
    text = target.read_text(encoding="utf-8")
    a = text.find(start)
    b = text.find(end, a + len(start))
    if a < 0 or b < 0:
        raise RuntimeError(f"Could not locate section boundaries in {path}")
    target.write_text(text[:a] + replacement.rstrip() + "\n\n" + text[b:], encoding="utf-8")


# The EXE resource, Qt window/taskbar icon, tray icon, and shortcut all use one ICO.
replace_all("main.py", '"assets", "eye.ico"', '"assets", "gamebreak.ico"')
replace_once("main.py", "from qt_theme import APP_QSS, BG, TEXT", "from qt_theme import APP_QSS, BG, TEXT, SURFACE, BORDER, SURFACE_HOVER, ACCENT")
replace_once(
    "main.py",
    'menu.setStyleSheet(f"QMenu{{background:#142338;color:{TEXT};border:1px solid #263B52;padding:6px;border-radius:10px;}} QMenu::item{{padding:8px 28px;border-radius:6px;}} QMenu::item:selected{{background:#1B2D43;color:#39D6C5;}} QMenu::separator{{height:1px;background:#263B52;margin:5px 9px;}}")',
    'menu.setStyleSheet(f"QMenu{{background:{SURFACE};color:{TEXT};border:1px solid {BORDER};padding:6px;border-radius:10px;}} QMenu::item{{padding:8px 28px;border-radius:6px;}} QMenu::item:selected{{background:{SURFACE_HOVER};color:{ACCENT};}} QMenu::separator{{height:1px;background:{BORDER};margin:5px 9px;}}")',
)

# New dark-navy, turquoise, and orange palette.
(ROOT / "qt_theme.py").write_text('''"""Game Break Timer theme: deep navy, vivid turquoise, and warm orange."""

BG = "#07182C"
BG_ALT = "#0C2037"
SURFACE = "#112A45"
SURFACE_HOVER = "#193955"
SURFACE_SOFT = "#132F49"
BORDER = "#294963"
TEXT = "#F4FAFF"
MUTED = "#ADC2D3"
DIM = "#7892A8"
ACCENT = "#32D9C6"
ACCENT_HOVER = "#61EBDD"
ACCENT_DARK = "#123F48"
AMBER = "#FF914D"
BLUE = "#78B8FF"
RED = "#F4777D"
TRACK = "#263F56"

APP_QSS = f"""
QWidget {{
    color: {TEXT};
    font-family: "Segoe UI Variable", "Segoe UI", sans-serif;
    font-size: 10pt;
}}
QMainWindow, QDialog {{ background: {BG}; }}
QLabel {{ background: transparent; }}
QToolTip {{ background: {SURFACE}; color: {TEXT}; border: 1px solid {BORDER}; padding: 6px 9px; border-radius: 7px; }}
QFrame#panel {{ background: {SURFACE}; border: 1px solid {BORDER}; border-radius: 24px; }}
QFrame#softPanel {{ background: {BG_ALT}; border: 1px solid {BORDER}; border-radius: 20px; }}
QPushButton {{
    background: {SURFACE_SOFT}; color: {TEXT}; border: 1px solid {BORDER};
    border-radius: 15px; padding: 10px 16px; font-weight: 600;
}}
QPushButton:hover {{ background: {SURFACE_HOVER}; border-color: #3D6681; }}
QPushButton:pressed {{ background: #20445D; }}
QPushButton:disabled {{ color: {DIM}; background: #142B40; border-color: #263F56; }}
QPushButton#primary {{ background: {ACCENT}; color: #06242D; border: 0; border-radius: 17px; padding: 13px 22px; font-size: 11pt; font-weight: 750; }}
QPushButton#primary:hover {{ background: {ACCENT_HOVER}; }}
QPushButton#primary:pressed {{ background: #25BBAE; }}
QPushButton#quiet {{ background: transparent; border: 1px solid {BORDER}; border-radius: 14px; padding: 9px 13px; color: {MUTED}; }}
QPushButton#quiet:hover {{ background: {SURFACE_HOVER}; color: {TEXT}; }}
QToolButton {{ background: transparent; border: 0; border-radius: 18px; padding: 6px; }}
QToolButton:hover {{ background: {SURFACE_HOVER}; }}
QComboBox {{ background: {BG_ALT}; border: 1px solid {BORDER}; border-radius: 11px; padding: 9px 12px; min-height: 20px; }}
QComboBox:hover {{ border-color: #50758F; }}
QComboBox::drop-down {{ border: 0; width: 28px; }}
QSlider::groove:horizontal {{ background: {TRACK}; height: 6px; border-radius: 3px; }}
QSlider::sub-page:horizontal {{ background: {ACCENT}; border-radius: 3px; }}
QSlider::add-page:horizontal {{ background: {TRACK}; border-radius: 3px; }}
QSlider::handle:horizontal {{ background: {TEXT}; border: 2px solid {ACCENT}; width: 15px; height: 15px; margin: -6px 0; border-radius: 8px; }}
QComboBox QAbstractItemView {{ background: {SURFACE}; color: {TEXT}; selection-background-color: {ACCENT_DARK}; border: 1px solid {BORDER}; padding: 5px; outline: 0; }}
QSpinBox {{ background: {BG_ALT}; border: 1px solid {BORDER}; border-radius: 10px; padding: 7px 9px; min-width: 46px; min-height: 22px; selection-background-color: {ACCENT_DARK}; }}
QSpinBox:focus {{ border-color: {ACCENT}; }}
QCheckBox {{ spacing: 10px; color: {TEXT}; padding: 4px 0; }}
QCheckBox::indicator {{ width: 19px; height: 19px; border: 1px solid #58758D; border-radius: 6px; background: {BG_ALT}; }}
QCheckBox::indicator:hover {{ border-color: {ACCENT}; }}
QCheckBox::indicator:checked {{ background: {ACCENT}; border-color: {ACCENT}; }}
QScrollArea {{ background: transparent; border: 0; }}
QScrollBar:vertical {{ background: transparent; width: 8px; margin: 3px; }}
QScrollBar::handle:vertical {{ background: #3A5973; border-radius: 4px; min-height: 24px; }}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0; }}
"""
''', encoding="utf-8")

replace_once(
    "qt_widgets.py",
    "from qt_theme import ACCENT, AMBER, BLUE, TRACK, TEXT, MUTED, DIM, SURFACE_HOVER, BG",
    "from qt_theme import ACCENT, AMBER, BLUE, TRACK, TEXT, MUTED, DIM, SURFACE_HOVER, BG, BORDER, SURFACE_SOFT",
)
replace_section(
    "qt_widgets.py",
    "class EyeMark(QWidget):",
    "class GearButton(QToolButton):",
    '''class GameMark(QWidget):
    """Tiny timer-and-controller brand mark; intentionally not eye-shaped."""
    def __init__(self, size=34, parent=None):
        super().__init__(parent)
        self.setFixedSize(size, size)

    def paintEvent(self, _event):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        scale = min(self.width(), self.height()) / 36.0
        p.translate((self.width() - 36 * scale) / 2, (self.height() - 36 * scale) / 2)
        p.scale(scale, scale)

        # Orange stopwatch body and top button.
        p.setPen(QPen(QColor(AMBER), 2.5, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        p.setBrush(Qt.BrushStyle.NoBrush)
        p.drawLine(QPointF(15.5, 3.2), QPointF(20.5, 3.2))
        p.drawLine(QPointF(18.0, 3.2), QPointF(18.0, 6.0))
        p.drawEllipse(QRectF(8.3, 5.4, 19.4, 19.4))
        p.drawLine(QPointF(18.0, 15.0), QPointF(23.0, 10.5))

        # Turquoise controller silhouette sits in front of the timer.
        body = QPainterPath()
        body.moveTo(10.0, 19.0)
        body.cubicTo(7.0, 18.5, 4.9, 21.0, 4.0, 27.1)
        body.cubicTo(3.2, 32.2, 7.7, 34.0, 10.7, 30.8)
        body.lineTo(14.2, 27.9)
        body.lineTo(21.8, 27.9)
        body.lineTo(25.3, 30.8)
        body.cubicTo(28.3, 34.0, 32.8, 32.2, 32.0, 27.1)
        body.cubicTo(31.1, 21.0, 29.0, 18.5, 26.0, 19.0)
        body.closeSubpath()
        p.setPen(QPen(QColor(BG), 1.0))
        p.setBrush(QColor(ACCENT))
        p.drawPath(body)

        # White D-pad and four warm-orange action buttons.
        p.setPen(QPen(QColor("#F4FAFF"), 2.2, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        p.drawLine(QPointF(10.0, 25.0), QPointF(15.0, 25.0))
        p.drawLine(QPointF(12.5, 22.5), QPointF(12.5, 27.5))
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QColor(AMBER))
        for x, y in ((24.3, 22.6), (27.4, 25.5), (24.3, 28.4), (21.2, 25.5)):
            p.drawEllipse(QRectF(x - 1.0, y - 1.0, 2.0, 2.0))
        p.end()


''',
)
replace_once(
    "qt_widgets.py",
    'button.setStyleSheet("QToolButton{background:#1B2D43;border:1px solid #304860;border-radius:10px;font-size:15pt;font-weight:600;} QToolButton:hover{background:#29425B;color:#39D6C5;}")',
    'button.setStyleSheet(f"QToolButton{{background:{SURFACE_SOFT};border:1px solid {BORDER};border-radius:10px;font-size:15pt;font-weight:600;}} QToolButton:hover{{background:{SURFACE_HOVER};color:{ACCENT};}}")',
)

replace_once("qt_windows.py", "from qt_theme import BG, BG_ALT, SURFACE, SURFACE_SOFT, BORDER, TEXT, MUTED, DIM, ACCENT, AMBER, BLUE", "from qt_theme import BG, BG_ALT, SURFACE, SURFACE_SOFT, BORDER, TEXT, MUTED, DIM, ACCENT, ACCENT_DARK, AMBER, BLUE")
replace_once("qt_windows.py", "from qt_widgets import EyeMark, GearButton", "from qt_widgets import GameMark, GearButton")
replace_all("qt_windows.py", "EyeMark(", "GameMark(")
replace_once("qt_windows.py", "background:#143B40;", "background:{ACCENT_DARK};")

replace_once("qt_notification.py", "from qt_theme import TEXT, MUTED, DIM, TRACK, ACCENT, AMBER, BLUE", "from qt_theme import TEXT, MUTED, DIM, TRACK, ACCENT, AMBER, BLUE, BG_ALT, BORDER")
replace_once("qt_notification.py", '"QFrame#noticeCard{background:#101C2C;border:1px solid #2B4058;"', 'f"QFrame#noticeCard{{background:{BG_ALT};border:1px solid {BORDER};"')

replace_once("Build Release.ps1", "assets\\eye.ico", "assets\\gamebreak.ico")
replace_once("Build Release.ps1", "--include-data-file=$icon=assets/eye.ico", "--include-data-file=$icon=assets/gamebreak.ico")
replace_once("Create Desktop Shortcut.vbs", "assets\\eye.ico", "assets\\gamebreak.ico")
replace_once("pyproject.toml", 'version = "0.2.0"', 'version = "0.3.0"')
replace_all("pyproject.toml", "assets/eye.ico", "assets/gamebreak.ico")

readme = ROOT / "README.md"
readme_text = readme.read_text(encoding="utf-8")
replace_readme_old = "نسخه ویندوزی تایمر بازی و استراحت که بر پایه رابط PySide6 برنامه Eye Rest ساخته شده است. ظاهر اصلی، حلقه تایمر، کنترل‌ها، تنظیمات عددی، System Tray و صداهای قبلی حفظ شده‌اند؛ صفحه تمام‌صفحه و قفل ورودی‌ها حذف شده‌اند."
replace_readme_new = "نسخه ویندوزی تایمر بازی و استراحت با رابط PySide6. در نسخه 0.3.0 هویت بصری مستقل دارد: آیکون کرنومتر و کنترلر بازی با رنگ‌های سرمه‌ای، فیروزه‌ای و نارنجی؛ آیکون در فایل اجرایی، نوار وظیفه و System Tray یکسان است."
if replace_readme_old not in readme_text:
    raise RuntimeError("README opening description did not match the expected 0.2.0 source")
readme_text = readme_text.replace("# Game Break Timer 0.2.0", "# Game Break Timer 0.3.0", 1)
readme_text = readme_text.replace(replace_readme_old, replace_readme_new, 1)
readme_section = "\n\n## تغییرات نسخه 0.3.0\n\n- آیکون جدید کرنومتر و کنترلر بازی جایگزین نشان چشم شد.\n- آیکون فایل اجرایی، پنجره، نوار وظیفه و System Tray یکسان شد.\n- تم برنامه به سرمه‌ای تیره با جزئیات فیروزه‌ای و نارنجی تغییر کرد.\n- نشان داخل پنجره و تنظیمات نیز با هویت بصری جدید هماهنگ شد.\n"
if "## تغییرات نسخه 0.3.0" not in readme_text:
    lines = readme_text.splitlines()
    readme_text = "\n".join(lines[:3]) + readme_section + "\n" + "\n".join(lines[3:]) + "\n"
readme.write_text(readme_text, encoding="utf-8")

(ROOT / "tools" / "make_icon.py").write_text('''"""Create a small preview from the checked-in Windows app icon."""
from __future__ import annotations

import os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
ICO = os.path.join(ASSETS, "gamebreak.ico")
PREVIEW = os.path.join(ASSETS, "gamebreak-32-preview.png")


def main() -> None:
    if not os.path.isfile(ICO):
        raise SystemExit(f"App icon is missing: {ICO}")
    with Image.open(ICO) as icon:
        icon.convert("RGBA").resize((32, 32), Image.Resampling.LANCZOS).save(PREVIEW)
    print("Created assets/gamebreak-32-preview.png from gamebreak.ico")


if __name__ == "__main__":
    main()
''', encoding="utf-8")

changelog = ROOT / "CHANGELOG_Refined.txt"
content = changelog.read_text(encoding="utf-8")
marker = "Version 0.3.0 - Visual identity refresh"
if marker not in content:
    content += "\n\n" + marker + "\n- Replaced the eye artwork with a distinctive orange stopwatch and turquoise game controller icon.\n- Applied the new app icon consistently to the executable, taskbar/window, and system tray.\n- Updated the interface to a deeper navy palette with brighter turquoise and orange accents.\n- Replaced the in-app eye mark with a compact timer/controller mark.\n"
    changelog.write_text(content, encoding="utf-8")

source_icon = ROOT / "gamebreak.ico"
assets_dir = ROOT / "assets"
if not source_icon.is_file():
    raise RuntimeError("gamebreak.ico is missing from the repository root")
assets_dir.mkdir(parents=True, exist_ok=True)
shutil.copy2(source_icon, assets_dir / "gamebreak.ico")
print("Applied Game Break Timer 0.3.0 visual refresh.")
