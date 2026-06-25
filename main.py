import sys
import time
import google.generativeai as genai

from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *

# =========================
# CONFIG
# =========================
API_KEY = "AQ.Ab8RN6LDuGAOj5iN1rGSXdR-AHc9uDxgR9P0FryaAx9loREjJw"
MODEL = "gemini-2.5-flash"

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel(MODEL)


class AIWorker(QThread):
    result = pyqtSignal(str)

    def __init__(self, prompt):
        super().__init__()
        self.prompt = prompt

    def run(self):
        try:
            response = model.generate_content(self.prompt)
            self.result.emit(response.text)
        except Exception as e:
            self.result.emit(f"Error: {e}")
class AuraOS(QMainWindow):
    def __init__(self):
        super().__init__()

        self.worker = None
        self.oldPos = None

        # Frameless window
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.resize(1400, 850)

        self.central = QWidget()
        self.setCentralWidget(self.central)

        self.main_layout = QVBoxLayout()
        self.main_layout.setContentsMargins(6, 6, 6, 6)
        self.main_layout.setSpacing(6)
        self.central.setLayout(self.main_layout)

        self.setStyleSheet("""
        QMainWindow {
            background-color: #03152b;
        }
        QWidget {
            color: white;
            font-family: Segoe UI;
        }
        """)

        self.build_ui()
class LiquidBackground(QWidget):
    def __init__(self):
        super().__init__()
        self.offset = 0

        self.timer = QTimer()
        self.timer.timeout.connect(self.animate)
        self.timer.start(30)

    def animate(self):
        self.offset += 1
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)

        grad = QLinearGradient(0, self.offset, self.width(), self.height())

        grad.setColorAt(0.0, QColor(0, 40, 90))
        grad.setColorAt(0.3, QColor(0, 120, 255))
        grad.setColorAt(0.6, QColor(0, 80, 200))
        grad.setColorAt(1.0, QColor(0, 10, 40))

        painter.fillRect(self.rect(), QBrush(grad))