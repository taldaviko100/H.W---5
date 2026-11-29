from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QComboBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class GraphWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Heat Transfer - Graphs")
        self.resize(700, 450)
        self.setupUI()

    def setupUI(self):
        self.body_combo = QComboBox()
        self.body_combo.addItems(["Body 1", "Body 2"])

        self.draw_button = QPushButton("Draw")
        self.clear_button = QPushButton("Clear")
        self.export_button = QPushButton("Export to CSV")

        # The plotting widget will be added at the graph stage.
        self.plot_area = QFrame()
        self.plot_area.setMinimumSize(400, 300)
        self.plot_area.setStyleSheet(
            "background-color: white;"
            "border: 1px solid gray;"
        )
        self.plot_layout = QVBoxLayout(self.plot_area)

        time_label = QLabel("Time (s)")
        time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        graph_panel = QVBoxLayout()
        graph_panel.addWidget(QLabel("Temperature (°C)"))
        graph_panel.addWidget(self.plot_area, 1)
        graph_panel.addWidget(time_label)

        controls_panel = QVBoxLayout()
        controls_panel.addWidget(QLabel("Select body"))
        controls_panel.addWidget(self.body_combo)
        controls_panel.addWidget(self.draw_button)
        controls_panel.addWidget(self.clear_button)
        controls_panel.addWidget(self.export_button)
        controls_panel.addStretch()

        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)
        main_layout.addLayout(graph_panel, 1)
        main_layout.addLayout(controls_panel)