import sys
import os
import subprocess
import platform

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel,
    QPushButton, QVBoxLayout, QHBoxLayout,
    QDialog, QFileDialog, QListWidget,
    QMessageBox, QLineEdit
)
from PySide6.QtCore import Qt, QTimer, QTime, QDate
from PySide6.QtGui import QFont


STYLE = """
QMainWindow, QDialog {
    background-color: #080b12;
}
QWidget {
    color: #ffffff;
    font-family: Segoe UI;
}
QLabel {
    color: white;
}
QPushButton {
    background-color: #151d2b;
    border: 1px solid #29374c;
    border-radius: 15px;
    padding: 15px;
    color: white;
    font-size: 15px;
}
QPushButton:hover {
    background-color: #263b58;
    border: 1px solid #6c9eff;
}
QListWidget {
    background: #111927;
    border: 1px solid #29374c;
    border-radius: 12px;
    padding: 10px;
}
QLineEdit {
    background: #111927;
    border: 1px solid #29374c;
    border-radius: 12px;
    padding: 12px;
    color: white;
}
"""


class MeshWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("MESH OS 0.2")
        self.resize(1250, 800)
        self.setMinimumSize(900, 600)
        self.setStyleSheet(STYLE)

        root = QWidget()
        self.setCentralWidget(root)

        layout = QVBoxLayout(root)
        layout.setContentsMargins(45, 25, 45, 25)

        brand = QLabel("M E S H")
        brand.setFont(QFont("Segoe UI", 20, QFont.Bold))
        layout.addWidget(brand)

        layout.addStretch()

        self.clock = QLabel()
        self.clock.setAlignment(Qt.AlignCenter)
        self.clock.setFont(QFont("Segoe UI Light", 75))
        layout.addWidget(self.clock)

        self.date = QLabel()
        self.date.setAlignment(Qt.AlignCenter)
        self.date.setStyleSheet("color: #8998b0; font-size: 17px;")
        layout.addWidget(self.date)

        welcome = QLabel("Your world. Your intelligence.")
        welcome.setAlignment(Qt.AlignCenter)
        welcome.setStyleSheet("font-size: 23px;")
        layout.addWidget(welcome)

        layout.addSpacing(30)

        ai = QPushButton("âœ¦   MESH AI ASSISTANT")
        ai.setMinimumHeight(75)
        ai.clicked.connect(self.open_ai)
        layout.addWidget(ai)

        layout.addSpacing(20)

        row = QHBoxLayout()

        buttons = [
            ("Files", self.open_files),
            ("Applications", self.open_apps),
            ("Settings", self.open_settings),
            ("System", self.open_system)
        ]

        for title, action in buttons:
            button = QPushButton(title)
            button.setMinimumHeight(110)
            button.clicked.connect(action)
            row.addWidget(button)

        layout.addLayout(row)
        layout.addStretch()

        self.status = QLabel("MESH OS 0.2 | INTERACTIVE PREVIEW")
        self.status.setAlignment(Qt.AlignCenter)
        self.status.setStyleSheet("color: #63738c;")
        layout.addWidget(self.status)

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_clock)
        self.timer.start(1000)

        self.update_clock()

    def update_clock(self):
        self.clock.setText(
            QTime.currentTime().toString("hh:mm:ss")
        )
        self.date.setText(
            QDate.currentDate().toString("dddd, dd MMMM yyyy")
        )

    def open_files(self):
        path = QFileDialog.getExistingDirectory(
            self, "MESH Files"
        )

        if path:
            os.startfile(path)

    def open_apps(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("MESH Applications")
        dialog.resize(450, 400)

        layout = QVBoxLayout(dialog)
        listing = QListWidget()

        apps = [
            "File Explorer",
            "Notepad",
            "Calculator",
            "Task Manager",
            "Windows Settings",
            "Command Prompt"
        ]

        listing.addItems(apps)
        layout.addWidget(listing)

        listing.itemDoubleClicked.connect(
            lambda item: self.launch_app(item.text())
        )

        dialog.exec()

    def launch_app(self, name):

        commands = {
            "File Explorer": "explorer.exe",
            "Notepad": "notepad.exe",
            "Calculator": "calc.exe",
            "Task Manager": "taskmgr.exe",
            "Command Prompt": "cmd.exe"
        }

        if name == "Windows Settings":
            os.startfile("ms-settings:")
            return

        command = commands.get(name)

        if command:
            subprocess.Popen(command)

    def open_settings(self):

        dialog = QDialog(self)
        dialog.setWindowTitle("MESH Settings")
        dialog.resize(450, 350)

        layout = QVBoxLayout(dialog)

        title = QLabel("SYSTEM SETTINGS")
        title.setFont(QFont("Segoe UI", 18, QFont.Bold))

        layout.addWidget(title)
        layout.addWidget(QLabel("MESH OS Version: 0.2"))
        layout.addWidget(QLabel("Theme: Dark Premium"))
        layout.addWidget(QLabel("Interface: PySide6"))
        layout.addWidget(QLabel("AI Engine: Not Connected"))

        close = QPushButton("Close")
        close.clicked.connect(dialog.accept)

        layout.addWidget(close)

        dialog.exec()

    def open_system(self):

        info = (
            f"Device: {platform.node()}\n"
            f"Operating System: {platform.system()} "
            f"{platform.release()}\n"
            f"Architecture: {platform.machine()}\n"
            f"Python: {platform.python_version()}"
        )

        QMessageBox.information(
            self, "MESH System Information", info
        )

    def open_ai(self):

        dialog = QDialog(self)
        dialog.setWindowTitle("MESH AI Assistant")
        dialog.resize(550, 400)

        layout = QVBoxLayout(dialog)

        title = QLabel("âœ¦ MESH AI")
        title.setFont(QFont("Segoe UI", 24, QFont.Bold))

        description = QLabel(
            "Your personal intelligent operating assistant."
        )

        self.ai_input = QLineEdit()
        self.ai_input.setPlaceholderText(
            "Ask MESH anything..."
        )

        send = QPushButton("Send")
        send.clicked.connect(self.ai_message)

        self.ai_output = QLabel(
            "MESH AI engine is not connected yet."
        )
        self.ai_output.setWordWrap(True)

        layout.addWidget(title)
        layout.addWidget(description)
        layout.addWidget(self.ai_input)
        layout.addWidget(send)
        layout.addWidget(self.ai_output)

        dialog.exec()

    def ai_message(self):

        text = self.ai_input.text().strip()

        if text:
            self.ai_output.setText(
                "Your message: " + text +
                "\n\nAI engine will be connected in the next version."
            )


app = QApplication(sys.argv)
app.setStyle("Fusion")

window = MeshWindow()
window.show()

sys.exit(app.exec())
