"""
=====================================================================
  INTERNET EXPLORER BUT THEN I GOT LOST  (v7.1 "Aero Final Edition")
  PyQt6 browser • XP/IE soul • Windows 7 Aero skin • ALL SVG icons
  + Frameless edge resizing + black text edition
  Requires: pip install PyQt6 PyQt6-WebEngine
=====================================================================
"""
import sys, os, json, random
from datetime import datetime

from PyQt6.QtCore import (Qt, QUrl, QSize, QPoint, QRectF, QTimer, QByteArray,
                          QEvent)
from PyQt6.QtGui import (QIcon, QPixmap, QPainter, QColor, QKeySequence,
                         QShortcut, QLinearGradient, QPen)
from PyQt6.QtSvg import QSvgRenderer
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                             QHBoxLayout, QLineEdit, QPushButton, QLabel,
                             QTabWidget, QStatusBar, QMenu, QDialog,
                             QListWidget, QProgressBar, QMessageBox,
                             QTextEdit, QInputDialog, QCheckBox)
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtWebEngineCore import QWebEnginePage, QWebEngineSettings

APP_NAME = "Internet Explorer but then I got lost"
DATA_FILE = os.path.join(os.path.expanduser("~"), ".ie_lost_data.json")
HOME_PAGE = "https://www.bing.com"
SEARCH_URL = "https://www.bing.com/search?q="
RESIZE_MARGIN = 6  # px grab zone around the frameless edges

# ---------------------------------------------------------------- DATA
def load_data():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {"bookmarks": [{"title": "MSN.com", "url": "https://www.msn.com"},
                              {"title": "Wikipedia", "url": "https://www.wikipedia.org"}],
                "history": [], "home": HOME_PAGE}

def save_data(data):
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=1)
    except Exception:
        pass

# ================================================================
#  WINDOWS 7 AERO SVG ICON SET
# ================================================================
SVGS = {
"globe": """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'>
<defs><radialGradient id='g' cx='35%' cy='30%' r='80%'>
<stop offset='0%' stop-color='#9FD4FF'/><stop offset='55%' stop-color='#2E8FE0'/><stop offset='100%' stop-color='#0B4C9C'/></radialGradient></defs>
<circle cx='16' cy='16' r='13' fill='url(#g)' stroke='#083A75' stroke-width='1'/>
<ellipse cx='16' cy='16' rx='6' ry='13' fill='none' stroke='#DFF1FF' stroke-width='1.2' opacity='0.85'/>
<path d='M3.5 12h25M3.5 20h25M16 3v26' stroke='#DFF1FF' stroke-width='1.2' fill='none' opacity='0.85'/>
<ellipse cx='11' cy='9' rx='6' ry='3.4' fill='white' opacity='0.35'/></svg>""",

"back": """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'>
<defs><linearGradient id='b' x1='0' y1='0' x2='0' y2='1'>
<stop offset='0%' stop-color='#8FD0FF'/><stop offset='50%' stop-color='#2F8FE8'/><stop offset='51%' stop-color='#1668C8'/><stop offset='100%' stop-color='#3FA0F0'/></linearGradient></defs>
<circle cx='16' cy='16' r='13.5' fill='url(#b)' stroke='#0A4A8F' stroke-width='1.2'/>
<path d='M19 8 L10 16 L19 24 L19 19.5 L23 19.5 L23 12.5 L19 12.5 Z' fill='white' stroke='#0A4A8F' stroke-width='0.8'/>
<ellipse cx='16' cy='9' rx='10' ry='5' fill='white' opacity='0.30'/></svg>""",

"forward": """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'>
<defs><linearGradient id='f' x1='0' y1='0' x2='0' y2='1'>
<stop offset='0%' stop-color='#B8E4FF'/><stop offset='50%' stop-color='#5FB0EE'/><stop offset='51%' stop-color='#2F7FD4'/><stop offset='100%' stop-color='#6FBCF5'/></linearGradient></defs>
<circle cx='16' cy='16' r='13.5' fill='url(#f)' stroke='#0A4A8F' stroke-width='1.2'/>
<path d='M13 8 L22 16 L13 24 L13 19.5 L9 19.5 L9 12.5 L13 12.5 Z' fill='white' stroke='#0A4A8F' stroke-width='0.8'/>
<ellipse cx='16' cy='9' rx='10' ry='5' fill='white' opacity='0.30'/></svg>""",

"stop": """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'>
<defs><linearGradient id='s' x1='0' y1='0' x2='0' y2='1'>
<stop offset='0%' stop-color='#FF9E8A'/><stop offset='50%' stop-color='#E04A2E'/><stop offset='51%' stop-color='#C22B12'/><stop offset='100%' stop-color='#F06A4A'/></linearGradient></defs>
<circle cx='16' cy='16' r='13.5' fill='url(#s)' stroke='#8F1A0A' stroke-width='1.2'/>
<path d='M11 11 L21 21 M21 11 L11 21' stroke='white' stroke-width='3.4' stroke-linecap='round'/>
<ellipse cx='16' cy='9' rx='10' ry='5' fill='white' opacity='0.30'/></svg>""",

"refresh": """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'>
<defs><linearGradient id='r' x1='0' y1='0' x2='0' y2='1'>
<stop offset='0%' stop-color='#A8F0A0'/><stop offset='50%' stop-color='#3FBF3F'/><stop offset='51%' stop-color='#1E941E'/><stop offset='100%' stop-color='#5FD85F'/></linearGradient></defs>
<path d='M26 16 a10 10 0 1 1 -4 -8' fill='none' stroke='url(#r)' stroke-width='4.6' stroke-linecap='round'/>
<path d='M26 16 a10 10 0 1 1 -4 -8' fill='none' stroke='#0F6B0F' stroke-width='1' opacity='0.5'/>
<path d='M21 3 L29 6 L23.5 12.5 Z' fill='#2FAF2F' stroke='#0F6B0F' stroke-width='0.8'/></svg>""",

"home": """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'>
<defs><linearGradient id='h' x1='0' y1='0' x2='0' y2='1'>
<stop offset='0%' stop-color='#FFE9A0'/><stop offset='100%' stop-color='#F0A828'/></linearGradient>
<linearGradient id='roof' x1='0' y1='0' x2='0' y2='1'>
<stop offset='0%' stop-color='#F06A4A'/><stop offset='100%' stop-color='#B02810'/></linearGradient></defs>
<rect x='7' y='14' width='18' height='14' fill='url(#h)' stroke='#8F5F0A' stroke-width='1'/>
<path d='M4 15 L16 4 L28 15 Z' fill='url(#roof)' stroke='#7F1A08' stroke-width='1'/>
<rect x='13' y='19' width='6' height='9' fill='#7FB8E8' stroke='#2A5F9C' stroke-width='0.8'/>
<rect x='21' y='6' width='3' height='6' fill='#C8C8C8' stroke='#7F7F7F' stroke-width='0.6'/></svg>""",

"go": """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'>
<defs><linearGradient id='go' x1='0' y1='0' x2='0' y2='1'>
<stop offset='0%' stop-color='#B8F5B0'/><stop offset='50%' stop-color='#4FCF4F'/><stop offset='51%' stop-color='#2AA52A'/><stop offset='100%' stop-color='#6FE06F'/></linearGradient></defs>
<circle cx='16' cy='16' r='13.5' fill='url(#go)' stroke='#146B14' stroke-width='1.2'/>
<path d='M12 8 L22 16 L12 24 Z' fill='white' stroke='#146B14' stroke-width='0.8'/>
<ellipse cx='16' cy='9' rx='10' ry='5' fill='white' opacity='0.30'/></svg>""",

"star": """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'>
<defs><linearGradient id='st' x1='0' y1='0' x2='0' y2='1'>
<stop offset='0%' stop-color='#FFF3B0'/><stop offset='50%' stop-color='#FFD42A'/><stop offset='100%' stop-color='#F0A000'/></linearGradient></defs>
<path d='M16 3 L20 12 L29.5 12.8 L22.3 19 L24.6 28.5 L16 23.4 L7.4 28.5 L9.7 19 L2.5 12.8 L12 12 Z'
fill='url(#st)' stroke='#B07800' stroke-width='1.1' stroke-linejoin='round'/></svg>""",

"plus": """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'>
<defs><linearGradient id='p' x1='0' y1='0' x2='0' y2='1'>
<stop offset='0%' stop-color='#D8F0FF'/><stop offset='50%' stop-color='#8FCBF2'/><stop offset='51%' stop-color='#5FA8E0'/><stop offset='100%' stop-color='#A8DCF8'/></linearGradient></defs>
<rect x='3' y='3' width='26' height='26' rx='5' fill='url(#p)' stroke='#2A6FA8' stroke-width='1.2'/>
<path d='M16 9 V23 M9 16 H23' stroke='#0A4A8F' stroke-width='3.6' stroke-linecap='round'/>
<path d='M16 9 V23 M9 16 H23' stroke='white' stroke-width='1.6' stroke-linecap='round'/></svg>""",

"lock": """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'>
<defs><linearGradient id='lk' x1='0' y1='0' x2='0' y2='1'>
<stop offset='0%' stop-color='#FFE9A0'/><stop offset='50%' stop-color='#F5C542'/><stop offset='100%' stop-color='#D89818'/></linearGradient></defs>
<path d='M10 14 v-4 a6 6 0 0 1 12 0 v4' fill='none' stroke='#8F8F98' stroke-width='3.2'/>
<rect x='7' y='13' width='18' height='15' rx='2.5' fill='url(#lk)' stroke='#8F6A0A' stroke-width='1.1'/>
<circle cx='16' cy='19.5' r='2.4' fill='#6B4E08'/>
<rect x='14.8' y='20' width='2.4' height='5' fill='#6B4E08'/></svg>""",

"clippy": """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'>
<defs><linearGradient id='c' x1='0' y1='0' x2='1' y2='1'>
<stop offset='0%' stop-color='#F0F4F8'/><stop offset='50%' stop-color='#B8C4D0'/><stop offset='100%' stop-color='#8894A4'/></linearGradient></defs>
<path d='M11 8 v14 a5 5 0 0 0 10 0 V9 a3.2 3.2 0 0 0 -6.4 0 v12 a1.6 1.6 0 0 0 3.2 0 V10'
fill='none' stroke='url(#c)' stroke-width='2.6' stroke-linecap='round'/>
<path d='M11 8 v14 a5 5 0 0 0 10 0 V9 a3.2 3.2 0 0 0 -6.4 0 v12 a1.6 1.6 0 0 0 3.2 0 V10'
fill='none' stroke='#5A6678' stroke-width='0.7' opacity='0.6'/>
<circle cx='12.5' cy='13' r='2.6' fill='white' stroke='#333' stroke-width='0.7'/>
<circle cx='19.5' cy='13' r='2.6' fill='white' stroke='#333' stroke-width='0.7'/>
<circle cx='12.9' cy='13.4' r='1.1' fill='#1A1A2E'/>
<circle cx='19.9' cy='13.4' r='1.1' fill='#1A1A2E'/></svg>""",

"search": """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'>
<defs><radialGradient id='mg' cx='35%' cy='30%' r='80%'>
<stop offset='0%' stop-color='#EAF6FF'/><stop offset='100%' stop-color='#9FCBEF'/></radialGradient></defs>
<line x1='19' y1='19' x2='27' y2='27' stroke='#7F5F2A' stroke-width='4.4' stroke-linecap='round'/>
<circle cx='13' cy='13' r='8.5' fill='url(#mg)' stroke='#2A6FA8' stroke-width='2'/>
<ellipse cx='10.5' cy='10' rx='3.5' ry='2.2' fill='white' opacity='0.7'/></svg>""",

"history": """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'>
<defs><radialGradient id='ck' cx='35%' cy='30%' r='85%'>
<stop offset='0%' stop-color='#FFFFFF'/><stop offset='100%' stop-color='#C8DCF0'/></radialGradient></defs>
<circle cx='16' cy='16' r='13' fill='url(#ck)' stroke='#2A6FA8' stroke-width='2'/>
<path d='M16 8 V16 L22 20' fill='none' stroke='#1A3F6B' stroke-width='2.4' stroke-linecap='round'/>
<circle cx='16' cy='16' r='1.6' fill='#C22B12'/></svg>""",

"lucky": """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'>
<defs><linearGradient id='dc' x1='0' y1='0' x2='1' y2='1'>
<stop offset='0%' stop-color='#FF8A7A'/><stop offset='100%' stop-color='#B01808'/></linearGradient></defs>
<rect x='4' y='4' width='24' height='24' rx='5' fill='url(#dc)' stroke='#7F1005' stroke-width='1.2'/>
<circle cx='10.5' cy='10.5' r='2.2' fill='white'/><circle cx='21.5' cy='10.5' r='2.2' fill='white'/>
<circle cx='16' cy='16' r='2.2' fill='white'/>
<circle cx='10.5' cy='21.5' r='2.2' fill='white'/><circle cx='21.5' cy='21.5' r='2.2' fill='white'/>
<rect x='6' y='6' width='20' height='8' rx='4' fill='white' opacity='0.22'/></svg>""",

"timemachine": """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'>
<defs><linearGradient id='tm' x1='0' y1='0' x2='0' y2='1'>
<stop offset='0%' stop-color='#D8B8F8'/><stop offset='100%' stop-color='#7A3FC0'/></linearGradient></defs>
<circle cx='16' cy='16' r='13' fill='url(#tm)' stroke='#4A1F80' stroke-width='1.4'/>
<path d='M9 16 a7 7 0 1 1 2.5 5.4' fill='none' stroke='white' stroke-width='2.4' stroke-linecap='round'/>
<path d='M8 12 L9 17 L13.5 14.5 Z' fill='white'/>
<path d='M16 11 V16 L20 18.5' fill='none' stroke='#FFE9A0' stroke-width='1.8' stroke-linecap='round'/></svg>""",

"stats": """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'>
<rect x='4' y='18' width='6' height='10' fill='#4FA8E8' stroke='#1A5F9C' stroke-width='0.8'/>
<rect x='13' y='11' width='6' height='17' fill='#5FD85F' stroke='#1E7F1E' stroke-width='0.8'/>
<rect x='22' y='5' width='6' height='23' fill='#F5C542' stroke='#9C7A0A' stroke-width='0.8'/>
<path d='M3 29 H29' stroke='#555' stroke-width='1.4'/></svg>""",

"dialup": """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'>
<defs><linearGradient id='md' x1='0' y1='0' x2='0' y2='1'>
<stop offset='0%' stop-color='#E8E8F0'/><stop offset='100%' stop-color='#98A0B0'/></linearGradient></defs>
<rect x='3' y='12' width='26' height='13' rx='2.5' fill='url(#md)' stroke='#4A5262' stroke-width='1.1'/>
<circle cx='8' cy='18.5' r='1.6' fill='#3FBF3F'/><circle cx='13' cy='18.5' r='1.6' fill='#F5C542'/>
<circle cx='18' cy='18.5' r='1.6' fill='#E04A2E'/>
<path d='M22 16 q2 -3 4 0 M22 20 q2 -3 4 0' stroke='#2A6FA8' stroke-width='1.3' fill='none'/>
<path d='M8 12 V7 a4 4 0 0 1 8 0' fill='none' stroke='#4A5262' stroke-width='1.6'/></svg>""",

"warning": """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'>
<defs><linearGradient id='w' x1='0' y1='0' x2='0' y2='1'>
<stop offset='0%' stop-color='#FFF3B0'/><stop offset='100%' stop-color='#F0A800'/></linearGradient></defs>
<path d='M16 3 L30 28 L2 28 Z' fill='url(#w)' stroke='#9C6F00' stroke-width='1.2' stroke-linejoin='round'/>
<rect x='14.6' y='11' width='2.8' height='9' rx='1.4' fill='#4A3200'/>
<circle cx='16' cy='24' r='1.8' fill='#4A3200'/></svg>""",
}

def svg_pixmap_from(svg, size):
    pm = QPixmap(size, size)
    pm.fill(Qt.GlobalColor.transparent)
    p = QPainter(pm)
    p.setRenderHint(QPainter.RenderHint.Antialiasing)
    QSvgRenderer(QByteArray(svg.encode())).render(p)
    p.end()
    return pm

def svg_icon(name, size=18):
    return QIcon(svg_pixmap_from(SVGS[name], size))

def svg_pixmap(name, size):
    return svg_pixmap_from(SVGS[name], size)

# ---------------------------------------------------------------- STYLE
XP_STYLE = """
QMainWindow, QWidget { background: #ECE9D8; color: #000000; font-family: 'Tahoma','Segoe UI',sans-serif; font-size: 12px; }
QLabel { color: #000000; }
QLineEdit { background: white; color: #000000; border: 2px inset #B4B4B4; padding: 3px 6px; selection-background-color: #316AC5; selection-color: white; }
QPushButton {
    background: qlineargradient(x1:0,y1:0,x2:0,y2:1, stop:0 #FFFFFF, stop:0.5 #ECE9D8, stop:1 #D6D2C2);
    border: 1px solid #7F9DB9; border-radius: 3px; padding: 4px 10px; color: #000000;
}
QPushButton:hover { background: qlineargradient(x1:0,y1:0,x2:0,y2:1, stop:0 #FFFDF5, stop:1 #F0E9C8); border: 1px solid #E5C365; }
QPushButton:pressed { background: #D6D2C2; border: 1px solid #7A7A5E; }
QTabWidget::pane { border: 1px solid #919B9C; background: #ECE9D8; top: -1px; }
QTabBar::tab {
    background: qlineargradient(x1:0,y1:0,x2:0,y2:1, stop:0 #F5F4EA, stop:1 #D8D4C0);
    border: 1px solid #919B9C; border-bottom: none;
    border-top-left-radius: 4px; border-top-right-radius: 4px;
    padding: 4px 8px; margin-right: 2px; min-width: 90px; max-width: 200px; color: #000000;
}
QTabBar::tab:selected { background: qlineargradient(x1:0,y1:0,x2:0,y2:1, stop:0 #FFFFFF, stop:1 #FCFBF5); font-weight: bold; color: #000000; }
QTabBar::tab:hover:!selected { background: #F6F3E2; }
QStatusBar { background: #ECE9D8; color: #000000; border-top: 1px solid #919B9C; }
QStatusBar QLabel { color: #000000; }
QProgressBar { border: 1px solid #7F9DB9; background: white; color: #000000; height: 14px; text-align: center; }
QProgressBar::chunk { background: qlineargradient(x1:0,y1:0,x2:0,y2:1, stop:0 #7FD47F, stop:0.5 #2FAF2F, stop:1 #5FD85F); width: 8px; margin: 1px; }
QMenu { background: #FFFFFF; color: #000000; border: 1px solid #919B9C; }
QMenu::item { padding: 4px 24px; color: #000000; }
QMenu::item:selected { background: #316AC5; color: white; }
QListWidget { background: white; color: #000000; border: 2px inset #B4B4B4; }
QListWidget::item:selected { background: #316AC5; color: white; }
QCheckBox { color: #000000; }
QScrollBar:vertical { background: #F1EFE2; width: 16px; border: 1px solid #ACA899; }
QScrollBar::handle:vertical { background: qlineargradient(x1:0,y1:0,x2:1,y2:0, stop:0 #F5F4EA, stop:1 #C9C5B2); border: 1px solid #7F9DB9; min-height: 24px; }
QScrollBar::add-line, QScrollBar::sub-line { height: 0; }
QToolTip { background: #FFFFE1; border: 1px solid black; color: black; padding: 2px; }
"""

TITLE_GRADIENT = ("qlineargradient(x1:0,y1:0,x2:0,y2:1,"
                  "stop:0 #4FA8E8, stop:0.10 #7FC4F5, stop:0.45 #2A7FD4,"
                  "stop:0.90 #1A5FB8, stop:1 #2A70C8)")

STATUS_LIES = [
    "Done", "Done, but with errors on page.", "Waiting for reply...",
    "Opening page http://...", "Contacting server...",
    "Downloading picture... 47%", "Trusted sites: 3 | Restricted: 9001",
    "Internet | Protected Mode: Off (living dangerously)",
    "Detecting proxy settings... forever", "Done (probably)",
]

CLIPPY_TIPS = [
    "It looks like you're trying to browse the internet. Would you like help?",
    "Did you know? You can press Ctrl+T to open a new tab!",
    "I see you've been browsing for a while. Have you tried turning it off and on again?",
    "Fun fact: This browser is legally distinct from Internet Explorer.",
    "Your connection speed is approximately: nostalgic.",
    "Tip: Bookmarks are saved to your home folder. Like a filing cabinet, but digital.",
    "I got lost too. That's why we're here together.",
    "Warning: The Back button may cause existential reflection.",
]

ERROR_PAGE_HTML = """
<html><body style="font-family:Tahoma;background:white;padding:30px;color:#000;">
<h2 style="color:#000;">The page cannot be displayed</h2>
<p>The page you are looking for is currently unavailable. The Web site might be
experiencing technical difficulties, or you may need to adjust your browser settings.</p>
<hr><p>Please try the following:</p>
<ul>
<li>Click the <b>Refresh</b> button, or try again later.</li>
<li>If you typed the page address in the Address bar, make sure that it is spelled correctly.</li>
<li>Blame the hamster powering the server.</li>
</ul>
<p style="color:#666;">Cannot find server or DNS Error<br>
Internet Explorer but then I got lost</p></body></html>
"""

# ================================================================
#  WIN7 CAPTION BUTTONS — BLACK GLYPHS + WHITE EMBOSS (authentic Aero)
# ================================================================
CAP_GLYPHS = {
"min": "<path d='M4 12 H14' stroke='{COL}' stroke-width='2.4' stroke-linecap='square'/>",
"max": "<rect x='4.5' y='4.5' width='9' height='9' fill='none' stroke='{COL}' stroke-width='2'/>",
"restore": ("<rect x='4' y='6.5' width='7.5' height='7.5' fill='none' stroke='{COL}' stroke-width='1.8'/>"
            "<path d='M6.5 6.5 V4 H14 V11.5 H11.5' fill='none' stroke='{COL}' stroke-width='1.8'/>"),
"close": "<path d='M4.5 4.5 L13.5 13.5 M13.5 4.5 L4.5 13.5' stroke='{COL}' stroke-width='2.6' stroke-linecap='round'/>",
}

class Win7CaptionButton(QPushButton):
    def __init__(self, kind):
        super().__init__()
        self.kind = kind
        self.hover = False
        self.pressed = False
        self.setFixedSize(46 if kind == "close" else 30, 21)
        self.setCursor(Qt.CursorShape.ArrowCursor)
        self.setToolTip({"min": "Minimize", "max": "Maximize", "close": "Close"}[kind])
        self.glyph = "max"

    def set_glyph(self, name):
        self.glyph = name
        self.update()

    def enterEvent(self, e): self.hover = True; self.update()
    def leaveEvent(self, e): self.hover = False; self.update()
    def mousePressEvent(self, e): self.pressed = True; self.update(); super().mousePressEvent(e)
    def mouseReleaseEvent(self, e): self.pressed = False; self.update(); super().mouseReleaseEvent(e)

    def paintEvent(self, e):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        w, h = self.width(), self.height()
        r = self.rect().adjusted(0, 0, -1, -1)

        if self.kind == "close":
            if self.pressed:
                top, mid, bot, edge = "#8F2410", "#7A1A08", "#A03A1C", "#4A0F04"
            elif self.hover:
                top, mid, bot, edge = "#F5A08A", "#E05535", "#F07850", "#7F1A08"
            else:
                top, mid, bot, edge = "#E88A72", "#C4482A", "#D86848", "#6B1505"
        else:
            if self.pressed:
                top, mid, bot, edge = "#2A5F9C", "#1A4A85", "#3570B0", "#0F2F5C"
            elif self.hover:
                top, mid, bot, edge = "#9FD0F5", "#5FA8E0", "#8FC8F0", "#1A4A85"
            else:
                top, mid, bot, edge = "#6FA8DC", "#3F7FC4", "#5F9CD8", "#123C74"

        grad = QLinearGradient(0, 0, 0, h)
        grad.setColorAt(0.0, QColor(top))
        grad.setColorAt(0.48, QColor(mid))
        grad.setColorAt(0.52, QColor(bot))
        grad.setColorAt(1.0, QColor(bot))
        radius = 4 if self.kind == "close" else 3
        p.setBrush(grad)
        p.setPen(QPen(QColor(edge), 1))
        p.drawRoundedRect(r, radius, radius)

        shine = QLinearGradient(0, 0, 0, h * 0.5)
        shine.setColorAt(0, QColor(255, 255, 255, 110))
        shine.setColorAt(1, QColor(255, 255, 255, 25))
        p.setBrush(shine)
        p.setPen(Qt.PenStyle.NoPen)
        p.drawRoundedRect(r.adjusted(1, 1, -1, -h // 2), 3, 3)

        p.setBrush(Qt.BrushStyle.NoBrush)
        p.setPen(QPen(QColor(255, 255, 255, 90), 1))
        p.drawRoundedRect(r.adjusted(1, 1, -2, -2), 3, 3)

        gx = (w - 18) // 2
        gy = (h - 18) // 2
        # white emboss shadow BELOW the black glyph = real Win7 look
        emboss_svg = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 18 18'>"
                      + CAP_GLYPHS[self.glyph].replace("{COL}", "#FFFFFF") + "</svg>")
        emboss = QSvgRenderer(QByteArray(emboss_svg.encode()))
        p.setOpacity(0.85)
        emboss.render(p, QRectF(gx, gy + 1, 18, 18))
        p.setOpacity(1.0)
        # BLACK glyph on top
        glyph_svg = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 18 18'>"
                     + CAP_GLYPHS[self.glyph].replace("{COL}", "#1A1A1A") + "</svg>")
        renderer = QSvgRenderer(QByteArray(glyph_svg.encode()))
        renderer.render(p, QRectF(gx, gy, 18, 18))
        p.end()

# ---------------------------------------------------------------- THROBBER
class Throbber(QLabel):
    def __init__(self):
        super().__init__()
        self.setFixedSize(28, 28)
        self.angle = 0
        self.spinning = False
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.render_frame()

    def tick(self):
        self.angle = (self.angle + 30) % 360
        self.render_frame()

    def render_frame(self):
        arc = ("<path d='M16 4 a12 12 0 0 1 12 12' fill='none' stroke='#7FD4FF' "
               "stroke-width='3.4' stroke-linecap='round'/>") if self.spinning else ""
        svg = f"""<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'>
<defs><radialGradient id='t' cx='35%' cy='30%' r='80%'>
<stop offset='0%' stop-color='#BFE4FF'/><stop offset='60%' stop-color='#2E8FE0'/><stop offset='100%' stop-color='#0B4C9C'/></radialGradient></defs>
<circle cx='16' cy='16' r='12' fill='url(#t)' stroke='#083A75' stroke-width='1'/>
<g transform='rotate({self.angle} 16 16)'>{arc}</g>
<text x='16' y='21.5' font-family='Georgia,serif' font-size='15' font-style='italic'
fill='white' text-anchor='middle' font-weight='bold'>e</text></svg>"""
        self.setPixmap(svg_pixmap_from(svg, 28))

    def start(self):
        if not self.spinning:
            self.spinning = True
            self.timer.start(80)

    def stop(self):
        self.spinning = False
        self.timer.stop()
        self.render_frame()

# ---------------------------------------------------------------- CLIPPY
class Clippy(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Lost Assistant")
        self.setWindowFlags(Qt.WindowType.Tool | Qt.WindowType.FramelessWindowHint)
        self.setFixedSize(260, 190)
        self.setStyleSheet("background:#FFFFE1; border:2px solid #7F9DB9;")
        lay = QVBoxLayout(self)
        face = QLabel()
        face.setPixmap(svg_pixmap("clippy", 52))
        face.setStyleSheet("border:none;")
        lay.addWidget(face, alignment=Qt.AlignmentFlag.AlignCenter)
        self.tip = QLabel(random.choice(CLIPPY_TIPS))
        self.tip.setWordWrap(True)
        self.tip.setStyleSheet("border:none; font-size:12px; color:#000000;")
        lay.addWidget(self.tip)
        btn = QPushButton("Go away")
        btn.clicked.connect(self.hide)
        lay.addWidget(btn)

    def say_something(self):
        self.tip.setText(random.choice(CLIPPY_TIPS))
        self.show()
        p = self.parent()
        if p:
            self.move(p.x() + p.width() - 290, p.y() + p.height() - 260)

# ================================================================
#  RESIZE FILTER — native hit-test resizing on the frameless window.
#  Installed on QApplication so it sees mouse events even when they
#  land on child widgets near the edges. All 8 directions.
# ================================================================
class ResizeFilter(QWidget):
    def __init__(self, window):
        super().__init__(window)
        self.win = window
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        self.hide()
        QApplication.instance().installEventFilter(self)

    def edges_at(self, global_pos):
        w = self.win
        if not w.isVisible() or w.isMaximized() or w.isFullScreen():
            return None
        pos = w.mapFromGlobal(global_pos)
        if not w.rect().contains(pos):
            return None
        m = RESIZE_MARGIN
        left   = pos.x() <= m
        right  = pos.x() >= w.width() - m
        top    = pos.y() <= m
        bottom = pos.y() >= w.height() - m
        E = Qt.Edge
        edges = None
        if top and left:     edges = E.TopEdge | E.LeftEdge
        elif top and right:  edges = E.TopEdge | E.RightEdge
        elif bottom and left:  edges = E.BottomEdge | E.LeftEdge
        elif bottom and right: edges = E.BottomEdge | E.RightEdge
        elif top:    edges = E.TopEdge
        elif bottom: edges = E.BottomEdge
        elif left:   edges = E.LeftEdge
        elif right:  edges = E.RightEdge
        return edges

    @staticmethod
    def cursor_for(edges):
        S = Qt.CursorShape
        E = Qt.Edge
        if edges in (E.TopEdge | E.LeftEdge, E.BottomEdge | E.RightEdge):
            return S.SizeFDiagCursor
        if edges in (E.TopEdge | E.RightEdge, E.BottomEdge | E.LeftEdge):
            return S.SizeBDiagCursor
        if edges in (E.TopEdge, E.BottomEdge):
            return S.SizeVerCursor
        return S.SizeHorCursor

    def eventFilter(self, obj, event):
        et = event.type()
        if et == QEvent.Type.MouseMove:
            edges = self.edges_at(event.globalPosition().toPoint())
            if edges is not None and event.buttons() == Qt.MouseButton.NoButton:
                QApplication.setOverrideCursor(self.cursor_for(edges))
            else:
                while QApplication.overrideCursor() is not None:
                    QApplication.restoreOverrideCursor()
        elif et == QEvent.Type.MouseButtonPress:
            if event.button() == Qt.MouseButton.LeftButton:
                edges = self.edges_at(event.globalPosition().toPoint())
                if edges is not None:
                    handle = self.win.windowHandle()
                    if handle:
                        handle.startSystemResize(edges)
                        return True  # swallow — OS takes over the drag
        elif et == QEvent.Type.Leave or et == QEvent.Type.WindowDeactivate:
            while QApplication.overrideCursor() is not None:
                QApplication.restoreOverrideCursor()
        return False

# ---------------------------------------------------------------- MAIN WINDOW
class LostIE(QMainWindow):
    def __init__(self):
        super().__init__()
        self.data = load_data()
        self.drag_pos = None
        self.fake_speed_mode = False
        self.zen = False

        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setWindowTitle(APP_NAME)
        self.setWindowIcon(svg_icon("globe", 32))
        self.resize(1200, 800)
        self.setMinimumSize(640, 420)
        self.setStyleSheet(XP_STYLE)

        root = QWidget()
        self.setCentralWidget(root)
        v = QVBoxLayout(root)
        v.setContentsMargins(3, 3, 3, 3)
        v.setSpacing(0)

        # ============ TITLE BAR (BLACK TEXT + Win7 white glow) ============
        self.titlebar = QWidget()
        self.titlebar.setFixedHeight(30)
        self.titlebar.setStyleSheet(f"background:{TITLE_GRADIENT}; border-top-left-radius:6px; border-top-right-radius:6px;")
        tb = QHBoxLayout(self.titlebar)
        tb.setContentsMargins(8, 3, 6, 3)
        tb.setSpacing(5)

        icon = QLabel()
        icon.setPixmap(svg_pixmap("globe", 18))
        icon.setStyleSheet("background:transparent;")
        tb.addWidget(icon)
        self.title_label = QLabel(APP_NAME)
        # BLACK text with the classic Win7 white aero-glow halo
        self.title_label.setStyleSheet(
            "color:#000000; font-weight:bold; background:transparent;"
            "text-shadow: 0 0 4px white;")
        self._apply_title_glow()
        tb.addWidget(self.title_label)
        tb.addStretch()

        self.btn_min = Win7CaptionButton("min");   self.btn_min.clicked.connect(self.showMinimized)
        self.btn_max = Win7CaptionButton("max");   self.btn_max.clicked.connect(self.toggle_max)
        self.btn_close = Win7CaptionButton("close"); self.btn_close.clicked.connect(self.close)
        for b in (self.btn_min, self.btn_max, self.btn_close):
            tb.addWidget(b)
        v.addWidget(self.titlebar)

        # ============ MENU BAR ============
        menubar = QWidget()
        menubar.setStyleSheet("background:#ECE9D8; border-bottom:1px solid #ACA899;")
        mb = QHBoxLayout(menubar)
        mb.setContentsMargins(4, 1, 4, 1)
        for name, builder in [("File", self.menu_file), ("Edit", self.menu_edit),
                              ("View", self.menu_view), ("Favorites", self.menu_favs),
                              ("Tools", self.menu_tools), ("Help", self.menu_help)]:
            b = QPushButton(name)
            b.setFlat(True)
            b.setStyleSheet("QPushButton{border:none; background:transparent; color:#000000; padding:3px 8px;} QPushButton:hover{background:#C1D2EE; border:1px solid #316AC5;}")
            b.clicked.connect(lambda _, n=name, f=builder: self.popup_menu(b, f()))
            mb.addWidget(b)
        mb.addStretch()
        self.throbber = Throbber()
        mb.addWidget(self.throbber)
        v.addWidget(menubar)

        # ============ NAV TOOLBAR ============
        nav = QWidget()
        nav.setStyleSheet("background:#ECE9D8; border-bottom:1px solid #ACA899;")
        nv = QHBoxLayout(nav)
        nv.setContentsMargins(4, 3, 4, 3)
        nv.setSpacing(3)

        def navbtn(icon_name, slot, tip, text=""):
            b = QPushButton(text)
            b.setIcon(svg_icon(icon_name, 20))
            b.setIconSize(QSize(20, 20))
            b.setToolTip(tip)
            b.clicked.connect(slot)
            nv.addWidget(b)
            return b

        navbtn("back", self.go_back, "Back to before", "Back")
        navbtn("forward", self.go_forward, "Forward into the unknown")
        navbtn("stop", self.stop_load, "Stop")
        navbtn("refresh", self.reload_page, "Refresh")
        navbtn("home", self.go_home, "Home")

        addr_icon = QLabel()
        addr_icon.setPixmap(svg_pixmap("globe", 16))
        nv.addWidget(addr_icon)
        addr_lbl = QLabel("Address")
        addr_lbl.setStyleSheet("color:#000000;")
        nv.addWidget(addr_lbl)
        self.address = QLineEdit()
        self.address.setPlaceholderText("Type an address, get lost anyway...")
        self.address.returnPressed.connect(self.navigate_from_bar)
        nv.addWidget(self.address, stretch=1)
        navbtn("go", self.navigate_from_bar, "Go!")

        s_icon = QLabel()
        s_icon.setPixmap(svg_pixmap("search", 16))
        nv.addWidget(s_icon)
        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("Search the web...")
        self.search_box.setFixedWidth(180)
        self.search_box.returnPressed.connect(self.do_search)
        nv.addWidget(self.search_box)
        v.addWidget(nav)

        # ============ BOOKMARKS BAR ============
        self.fav_bar = QWidget()
        self.fav_bar.setStyleSheet("background:#F6F5EC; border-bottom:1px solid #ACA899;")
        self.fav_layout = QHBoxLayout(self.fav_bar)
        self.fav_layout.setContentsMargins(6, 2, 6, 2)
        self.fav_layout.setSpacing(2)
        star = QLabel()
        star.setPixmap(svg_pixmap("star", 14))
        self.fav_layout.addWidget(star)
        links_lbl = QLabel("Links")
        links_lbl.setStyleSheet("color:#000000;")
        self.fav_layout.addWidget(links_lbl)
        self.fav_layout.addStretch()
        v.addWidget(self.fav_bar)
        self.rebuild_fav_bar()

        # ============ TABS ============
        self.tabs = QTabWidget()
        self.tabs.setTabsClosable(True)
        self.tabs.setMovable(True)
        self.tabs.setDocumentMode(True)
        self.tabs.tabCloseRequested.connect(self.close_tab)
        self.tabs.currentChanged.connect(self.tab_changed)

        corner = QWidget()
        cl = QHBoxLayout(corner)
        cl.setContentsMargins(2, 0, 2, 0)
        newtab = QPushButton()
        newtab.setIcon(svg_icon("plus", 16))
        newtab.setIconSize(QSize(16, 16))
        newtab.setToolTip("New Tab (Ctrl+T)")
        newtab.setFixedSize(28, 24)
        newtab.clicked.connect(lambda: self.add_tab(QUrl(HOME_PAGE)))
        cl.addWidget(newtab)
        self.tabs.setCornerWidget(corner, Qt.Corner.TopRightCorner)
        v.addWidget(self.tabs, stretch=1)

        # ============ STATUS BAR ============
        self.status = QStatusBar()
        self.setStatusBar(self.status)
        self.progress = QProgressBar()
        self.progress.setFixedWidth(160)
        self.progress.setVisible(False)
        self.status.addPermanentWidget(self.progress)
        self.zone_icon = QLabel()
        self.zone_icon.setPixmap(svg_pixmap("globe", 14))
        self.status.addPermanentWidget(self.zone_icon)
        self.zone = QLabel("Internet")
        self.zone.setStyleSheet("color:#000000;")
        self.status.addPermanentWidget(self.zone)
        self.status.showMessage("Done")

        self.lie_timer = QTimer(self)
        self.lie_timer.timeout.connect(lambda: self.status.showMessage(random.choice(STATUS_LIES), 4000))
        self.lie_timer.start(15000)

        self.clippy = Clippy(self)
        self.clippy_timer = QTimer(self)
        self.clippy_timer.timeout.connect(self.clippy.say_something)
        self.clippy_timer.start(180000)

        QShortcut(QKeySequence("Ctrl+T"), self, activated=lambda: self.add_tab(QUrl(HOME_PAGE)))
        QShortcut(QKeySequence("Ctrl+W"), self, activated=lambda: self.close_tab(self.tabs.currentIndex()))
        QShortcut(QKeySequence("Ctrl+L"), self, activated=self.address.setFocus)
        QShortcut(QKeySequence("Ctrl+D"), self, activated=self.add_bookmark)
        QShortcut(QKeySequence("Ctrl+H"), self, activated=self.show_history)
        QShortcut(QKeySequence("F5"), self, activated=self.reload_page)
        QShortcut(QKeySequence("F11"), self, activated=self.toggle_zen)
        QShortcut(QKeySequence("Alt+Left"), self, activated=self.go_back)
        QShortcut(QKeySequence("Alt+Right"), self, activated=self.go_forward)
        QShortcut(QKeySequence("Ctrl+Shift+T"), self, activated=self.reopen_closed_tab)
        QShortcut(QKeySequence("Ctrl++"), self, activated=lambda: self.zoom(0.1))
        QShortcut(QKeySequence("Ctrl+-"), self, activated=lambda: self.zoom(-0.1))

        self.closed_tabs = []
        self.add_tab(QUrl(self.data.get("home", HOME_PAGE)))

        # RESIZING — activate after everything exists
        self.resize_filter = ResizeFilter(self)

    def _apply_title_glow(self):
        """Qt stylesheets ignore text-shadow, so do the REAL Win7 glow:
        QGraphicsDropShadowEffect, white, zero offset = halo around black text."""
        from PyQt6.QtWidgets import QGraphicsDropShadowEffect
        glow = QGraphicsDropShadowEffect(self)
        glow.setColor(QColor(255, 255, 255, 230))
        glow.setOffset(0, 0)
        glow.setBlurRadius(12)
        self.title_label.setGraphicsEffect(glow)

    # ---------------- MENUS ----------------
    def popup_menu(self, btn, menu):
        menu.exec(btn.mapToGlobal(QPoint(0, btn.height())))

    def menu_file(self):
        m = QMenu(self)
        m.addAction("New Tab\tCtrl+T", lambda: self.add_tab(QUrl(HOME_PAGE))).setIcon(svg_icon("plus", 16))
        m.addAction("Reopen Closed Tab\tCtrl+Shift+T", self.reopen_closed_tab).setIcon(svg_icon("history", 16))
        m.addSeparator()
        m.addAction("Print Page...", self.print_page)
        m.addAction("Save Page As HTML...", self.save_page)
        m.addSeparator()
        m.addAction("Exit", self.close)
        return m

    def menu_edit(self):
        m = QMenu(self)
        m.addAction("Copy URL", lambda: QApplication.clipboard().setText(self.address.text()))
        m.addAction("Paste && Go", lambda: (self.address.setText(QApplication.clipboard().text()), self.navigate_from_bar()))
        m.addAction("Find in Page...", self.find_in_page).setIcon(svg_icon("search", 16))
        return m

    def menu_view(self):
        m = QMenu(self)
        m.addAction("Zoom In\tCtrl++", lambda: self.zoom(0.1))
        m.addAction("Zoom Out\tCtrl+-", lambda: self.zoom(-0.1))
        m.addAction("Reset Zoom", lambda: self.cur_view().setZoomFactor(1.0))
        m.addSeparator()
        m.addAction("View Source (nerd mode)", self.view_source)
        m.addAction("Full Screen\tF11", self.toggle_zen)
        m.addAction("Toggle Bookmarks Bar", lambda: self.fav_bar.setVisible(not self.fav_bar.isVisible()))
        return m

    def menu_favs(self):
        m = QMenu(self)
        m.addAction("Add to Favorites...\tCtrl+D", self.add_bookmark).setIcon(svg_icon("star", 16))
        m.addAction("Organize Favorites...", self.manage_bookmarks).setIcon(svg_icon("star", 16))
        m.addSeparator()
        for bm in self.data["bookmarks"]:
            m.addAction(bm["title"], lambda u=bm["url"]: self.add_tab(QUrl(u))).setIcon(svg_icon("star", 16))
        return m

    def menu_tools(self):
        m = QMenu(self)
        m.addAction("Internet Options...", self.internet_options).setIcon(svg_icon("globe", 16))
        m.addAction("History\tCtrl+H", self.show_history).setIcon(svg_icon("history", 16))
        m.addAction("Clear Browsing Data...", self.clear_data).setIcon(svg_icon("warning", 16))
        m.addSeparator()
        m.addAction("Dial-Up Speed Simulator (nobody asked)", self.toggle_dialup).setIcon(svg_icon("dialup", 16))
        m.addAction("Summon the Assistant", self.clippy.say_something).setIcon(svg_icon("clippy", 16))
        m.addAction("Feeling Lucky (random website)", self.feeling_lucky).setIcon(svg_icon("lucky", 16))
        m.addAction("Time Machine: Wayback this page", self.wayback).setIcon(svg_icon("timemachine", 16))
        m.addAction("Where Am I? (page stats)", self.page_stats).setIcon(svg_icon("stats", 16))
        return m

    def menu_help(self):
        m = QMenu(self)
        m.addAction("About Internet Explorer but then I got lost", self.about).setIcon(svg_icon("globe", 16))
        m.addAction("Help Topics (there are none)", lambda: QMessageBox.information(self, "Help", "Have you tried clicking things?"))
        return m

    # ---------------- TABS ----------------
    def add_tab(self, url, switch=True):
        view = QWebEngineView()
        s = view.settings()
        s.setAttribute(QWebEngineSettings.WebAttribute.JavascriptEnabled, True)
        s.setAttribute(QWebEngineSettings.WebAttribute.PluginsEnabled, True)
        s.setAttribute(QWebEngineSettings.WebAttribute.FullScreenSupportEnabled, True)
        s.setAttribute(QWebEngineSettings.WebAttribute.ScrollAnimatorEnabled, True)
        view.page().profile().setHttpUserAgent(
            "Mozilla/5.0 (Windows NT 6.1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36 IE-but-lost/7.1")
        view.page().windowCloseRequested.connect(lambda v=view: self.close_tab(self.tabs.indexOf(v)))
        view.page().featurePermissionRequested.connect(lambda origin, feat, p=view.page(): p.setFeaturePermission(origin, feat, QWebEnginePage.PermissionPolicy.PermissionGrantedByUser))

        idx = self.tabs.addTab(view, "New Tab")
        self.tabs.setTabIcon(idx, svg_icon("globe", 16))
        view.urlChanged.connect(lambda u, v=view: self.on_url_changed(v, u))
        view.loadStarted.connect(lambda v=view: self.on_load_started(v))
        view.loadProgress.connect(lambda p, v=view: self.on_progress(v, p))
        view.loadFinished.connect(lambda ok, v=view: self.on_load_finished(v, ok))
        view.titleChanged.connect(lambda t, v=view: self.on_title(v, t))
        view.iconChanged.connect(lambda ic, v=view: self.tabs.setTabIcon(self.tabs.indexOf(v), ic))
        view.page().linkHovered.connect(lambda l: self.status.showMessage(l, 3000) if l else None)
        view.load(url)
        if switch:
            self.tabs.setCurrentIndex(idx)
        return view

    def cur_view(self):
        return self.tabs.currentWidget()

    def close_tab(self, idx):
        if idx < 0: return
        w = self.tabs.widget(idx)
        self.closed_tabs.append(w.url().toString())
        self.tabs.removeTab(idx)
        w.deleteLater()
        if self.tabs.count() == 0:
            self.add_tab(QUrl(self.data.get("home", HOME_PAGE)))

    def reopen_closed_tab(self):
        if self.closed_tabs:
            self.add_tab(QUrl(self.closed_tabs.pop()))
        else:
            self.status.showMessage("No lost tabs to recover.", 3000)

    def tab_changed(self, idx):
        v = self.tabs.widget(idx)
        if v:
            self.address.setText(v.url().toString())
            self.update_title(v)

    def on_title(self, view, title):
        idx = self.tabs.indexOf(view)
        if idx >= 0:
            t = title[:24] + ("…" if len(title) > 24 else "")
            self.tabs.setTabText(idx, t or "Untitled")
            self.tabs.setTabToolTip(idx, title)
        if view is self.cur_view():
            self.update_title(view)

    def update_title(self, view):
        t = view.title() or "New Tab"
        self.title_label.setText(f"{t} - {APP_NAME}")
        self.setWindowTitle(f"{t} - {APP_NAME}")

    # ---------------- LOADING (REAL) ----------------
    def on_load_started(self, view):
        if view is self.cur_view():
            self.throbber.start()
            self.progress.setVisible(True)
            self.progress.setValue(0)
            self.status.showMessage("Opening page...")

    def on_progress(self, view, p):
        if view is self.cur_view():
            self.progress.setValue(p)
            self.status.showMessage(f"Loading... {p}%")

    def on_load_finished(self, view, ok):
        url = view.url().toString()
        if ok and url.startswith("http"):
            self.data["history"].insert(0, {"title": view.title() or url, "url": url,
                                            "time": datetime.now().strftime("%Y-%m-%d %H:%M")})
            self.data["history"] = self.data["history"][:500]
            save_data(self.data)
        if not ok and url.startswith("http"):
            view.setHtml(ERROR_PAGE_HTML, QUrl("about:error"))
        if view is self.cur_view():
            self.throbber.stop()
            self.progress.setVisible(False)
            self.status.showMessage("Done" if ok else "Done, but with errors on page.", 5000)

    def on_url_changed(self, view, url):
        if view is self.cur_view():
            self.address.setText(url.toString())
            secure = url.scheme() == "https"
            self.zone_icon.setPixmap(svg_pixmap("lock" if secure else "globe", 14))
            self.zone.setText("Secure-ish" if secure else "Internet")

    # ---------------- NAVIGATION ----------------
    def navigate_from_bar(self):
        text = self.address.text().strip()
        if not text: return
        if text.startswith(("http://", "https://", "about:", "file://")):
            url = QUrl(text)
        elif "." in text and " " not in text:
            url = QUrl("https://" + text)
        else:
            url = QUrl(SEARCH_URL + text.replace(" ", "+"))
        self.cur_view().load(url)

    def do_search(self):
        q = self.search_box.text().strip()
        if q:
            self.add_tab(QUrl(SEARCH_URL + q.replace(" ", "+")))

    def go_back(self): self.cur_view().back()
    def go_forward(self): self.cur_view().forward()
    def reload_page(self): self.cur_view().reload()
    def stop_load(self): self.cur_view().stop(); self.throbber.stop(); self.progress.setVisible(False)
    def go_home(self): self.cur_view().load(QUrl(self.data.get("home", HOME_PAGE)))

    # ---------------- BOOKMARKS ----------------
    def rebuild_fav_bar(self):
        while self.fav_layout.count() > 3:
            item = self.fav_layout.takeAt(2)
            if item.widget(): item.widget().deleteLater()
        for bm in self.data["bookmarks"][:12]:
            b = QPushButton(bm["title"][:18])
            b.setIcon(svg_icon("star", 14))
            b.setIconSize(QSize(14, 14))
            b.setStyleSheet("QPushButton{border:none; background:transparent; color:#000000; padding:2px 6px;} QPushButton:hover{background:#C1D2EE; border:1px solid #316AC5;}")
            b.setToolTip(bm["url"])
            b.clicked.connect(lambda _, u=bm["url"]: self.cur_view().load(QUrl(u)))
            self.fav_layout.insertWidget(self.fav_layout.count() - 1, b)

    def add_bookmark(self):
        v = self.cur_view()
        title, ok = QInputDialog.getText(self, "Add Favorite", "Name:", text=v.title() or v.url().toString())
        if ok and title:
            self.data["bookmarks"].append({"title": title, "url": v.url().toString()})
            save_data(self.data)
            self.rebuild_fav_bar()
            self.status.showMessage(f"Added '{title}' to Favorites", 3000)

    def manage_bookmarks(self):
        d = QDialog(self); d.setWindowTitle("Organize Favorites"); d.resize(420, 340)
        d.setWindowIcon(svg_icon("star", 24))
        lay = QVBoxLayout(d)
        lst = QListWidget()
        for bm in self.data["bookmarks"]:
            lst.addItem(QListWidgetItem(svg_icon("star", 16), f"{bm['title']}  —  {bm['url']}"))
        lay.addWidget(lst)
        row = QHBoxLayout()
        def delete():
            r = lst.currentRow()
            if r >= 0:
                del self.data["bookmarks"][r]; lst.takeItem(r)
                save_data(self.data); self.rebuild_fav_bar()
        def openit():
            r = lst.currentRow()
            if r >= 0:
                self.add_tab(QUrl(self.data["bookmarks"][r]["url"])); d.accept()
        b1 = QPushButton("Open"); b1.clicked.connect(openit)
        b2 = QPushButton("Delete"); b2.clicked.connect(delete)
        b3 = QPushButton("Close"); b3.clicked.connect(d.accept)
        for b in (b1, b2, b3): row.addWidget(b)
        lay.addLayout(row)
        d.exec()

    # ---------------- HISTORY ----------------
    def show_history(self):
        d = QDialog(self); d.setWindowTitle("History"); d.resize(520, 400)
        d.setWindowIcon(svg_icon("history", 24))
        lay = QVBoxLayout(d)
        lst = QListWidget()
        for h in self.data["history"]:
            lst.addItem(QListWidgetItem(svg_icon("history", 16), f"[{h['time']}] {h['title']}  —  {h['url']}"))
        lay.addWidget(lst)
        row = QHBoxLayout()
        def openit():
            r = lst.currentRow()
            if r >= 0:
                self.add_tab(QUrl(self.data["history"][r]["url"])); d.accept()
        def clear():
            self.data["history"] = []; save_data(self.data); lst.clear()
        b1 = QPushButton("Open"); b1.clicked.connect(openit)
        b2 = QPushButton("Clear History"); b2.clicked.connect(clear)
        b3 = QPushButton("Close"); b3.clicked.connect(d.accept)
        for b in (b1, b2, b3): row.addWidget(b)
        lay.addLayout(row)
        d.exec()

    # ---------------- TOOLS ----------------
    def internet_options(self):
        d = QDialog(self); d.setWindowTitle("Internet Options"); d.resize(380, 220)
        d.setWindowIcon(svg_icon("globe", 24))
        lay = QVBoxLayout(d)
        lbl = QLabel("Home page:"); lbl.setStyleSheet("color:#000000;")
        lay.addWidget(lbl)
        home = QLineEdit(self.data.get("home", HOME_PAGE)); lay.addWidget(home)
        fake = QCheckBox("Enable Nostalgia Mode (does nothing, feels great)")
        fake.setChecked(True); lay.addWidget(fake)
        row = QHBoxLayout()
        def ok():
            self.data["home"] = home.text().strip() or HOME_PAGE
            save_data(self.data); d.accept()
        b1 = QPushButton("OK"); b1.clicked.connect(ok)
        b2 = QPushButton("Cancel"); b2.clicked.connect(d.reject)
        row.addWidget(b1); row.addWidget(b2); lay.addLayout(row)
        d.exec()

    def clear_data(self):
        box = QMessageBox(self)
        box.setWindowTitle("Delete Browsing History")
        box.setText("Delete history AND favorites? The Assistant will judge you.")
        box.setIconPixmap(svg_pixmap("warning", 40))
        box.setStandardButtons(QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if box.exec() == QMessageBox.StandardButton.Yes:
            self.data["history"] = []; self.data["bookmarks"] = []
            save_data(self.data); self.rebuild_fav_bar()
            self.status.showMessage("All evidence destroyed.", 4000)

    def toggle_dialup(self):
        self.fake_speed_mode = not self.fake_speed_mode
        if self.fake_speed_mode:
            self.status.showMessage("Dial-Up Simulator ON — connecting at 56k... please hold.", 6000)
            self.clippy.tip.setText("SCREEEEE—BEEP BOOP—KRRRSSHHH. You are now connected at 56 kbps. It's 1998. Enjoy.")
            self.clippy.say_something()
        else:
            self.status.showMessage("Dial-Up Simulator OFF. Welcome back to the future.", 4000)

    def feeling_lucky(self):
        sites = ["https://en.wikipedia.org/wiki/Special:Random",
                 "https://theuselessweb.com", "https://neal.fun",
                 "https://archive.org", "https://www.cameronsworld.net",
                 "https://pointerpointer.com", "https://zoomquilt.org"]
        self.add_tab(QUrl(random.choice(sites)))
        self.status.showMessage("Rolling the dice of the internet...", 4000)

    def wayback(self):
        u = self.cur_view().url().toString()
        if u.startswith("http"):
            self.add_tab(QUrl("https://web.archive.org/web/*/" + u))
        else:
            self.status.showMessage("Nothing to time-travel here.", 3000)

    def page_stats(self):
        self.cur_view().page().toPlainText(lambda txt: QMessageBox.information(
            self, "Where Am I?",
            f"URL: {self.cur_view().url().toString()}\n"
            f"Title: {self.cur_view().title()}\n"
            f"Words on page: ~{len(txt.split())}\n"
            f"Characters: {len(txt)}\n"
            f"Zoom: {int(self.cur_view().zoomFactor()*100)}%\n"
            f"Vibe: {'immaculate' if len(txt) > 500 else 'suspiciously empty'}"))

    def view_source(self):
        self.cur_view().page().toHtml(self._show_source)

    def _show_source(self, html):
        d = QDialog(self); d.setWindowTitle("Source — nerd mode"); d.resize(700, 500)
        lay = QVBoxLayout(d)
        te = QTextEdit(); te.setPlainText(html)
        te.setStyleSheet("font-family:Consolas,monospace; background:#001100; color:#00FF66;")
        lay.addWidget(te)
        d.exec()

    def find_in_page(self):
        text, ok = QInputDialog.getText(self, "Find", "Find in page:")
        if ok and text:
            self.cur_view().findText(text)

    def print_page(self):
        self.status.showMessage("Printing... just kidding, printers are evil.", 4000)
        QMessageBox.information(self, "Print", "This feature exists purely for authenticity.\nIE never printed anything correctly either.")

    def save_page(self):
        path, ok = QInputDialog.getText(self, "Save Page", "Filename:", text="page.html")
        if ok and path:
            self.cur_view().page().toHtml(lambda h: self._write_html(path, h))

    def _write_html(self, path, html):
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(html)
            self.status.showMessage(f"Saved to {path}", 4000)
        except Exception as e:
            QMessageBox.warning(self, "Error", str(e))

    def zoom(self, delta):
        v = self.cur_view()
        v.setZoomFactor(max(0.25, min(5.0, v.zoomFactor() + delta)))
        self.status.showMessage(f"Zoom: {int(v.zoomFactor()*100)}%", 2000)

    def toggle_zen(self):
        self.zen = not self.zen
        self.titlebar.setVisible(not self.zen)
        self.fav_bar.setVisible(not self.zen)
        if self.zen: self.showFullScreen()
        else: self.showNormal()

    def about(self):
        box = QMessageBox(self)
        box.setWindowTitle("About")
        box.setIconPixmap(svg_pixmap("globe", 48))
        box.setText(f"<h3>{APP_NAME}</h3>"
                    "<p>Version 7.1 'Aero Final Edition'</p>"
                    "<p>Built with PyQt6 + QtWebEngine + hand-drawn Aero SVGs.<br>"
                    "Now with real edge resizing and black text.<br>"
                    "Based on absolutely nothing. Inspired by everything.</p>"
                    "<p>© 1998–2026 Somewhere On The Information Superhighway</p>")
        box.exec()

    # ---------------- FRAMELESS DRAG / MAXIMIZE ----------------
    def toggle_max(self):
        if self.isMaximized():
            self.showNormal()
            self.btn_max.set_glyph("max")
            self.btn_max.setToolTip("Maximize")
        else:
            self.showMaximized()
            self.btn_max.set_glyph("restore")
            self.btn_max.setToolTip("Restore")

    def mousePressEvent(self, e):
        if e.button() == Qt.MouseButton.LeftButton and self.titlebar.underMouse():
            self.drag_pos = e.globalPosition().toPoint() - self.frameGeometry().topLeft()
            e.accept()

    def mouseMoveEvent(self, e):
        if self.drag_pos and e.buttons() & Qt.MouseButton.LeftButton and not self.isMaximized():
            self.move(e.globalPosition().toPoint() - self.drag_pos)
            e.accept()

    def mouseReleaseEvent(self, e):
        self.drag_pos = None

    def mouseDoubleClickEvent(self, e):
        if self.titlebar.underMouse():
            self.toggle_max()

    def closeEvent(self, e):
        save_data(self.data)
        e.accept()

# ---------------------------------------------------------------- RUN
if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setApplicationName(APP_NAME)
    win = LostIE()
    win.show()
    sys.exit(app.exec())