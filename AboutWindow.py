from pathlib import Path
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget

class AboutWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Heat Transfer - About")
        self.resize(500, 330)

        title = QLabel("Heat Transfer")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 24px;" "font-weight: bold;")

        image_path = Path(__file__).with_name("heat_transfer.svg")

        picture = QLabel()
        picture.setPixmap(QPixmap(str(image_path)))
        picture.setAlignment(Qt.AlignmentFlag.AlignCenter)

        description = QLabel(
            "A simulation of heat transfer between two bodies.\n\n"
            "The user sets the initial temperatures, masses, "
            "specific heat capacities and thermal conductivity.\n\n"
            "The simulation will show temperature changes over time "
            "and allow plotting and exporting the results."
        )
        description.setWordWrap(True)

        self.github_label = QLabel('<a href="https://github.com/taldaviko100/H.W---5">' 'Project on GitHub</a>')
        self.github_label.setOpenExternalLinks(True)
        self.github_label.setStyleSheet("font-size: 20px;")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        layout.addWidget(title)
        layout.addWidget(picture)
        layout.addWidget(description)
        layout.addWidget(self.github_label)
        layout.addStretch()