import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QDoubleSpinBox,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSlider,
    QVBoxLayout,
    QWidget,
)

from AboutWindow import AboutWindow
from GraphWindow import GraphWindow
class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Heat Transfer")
        self.resize(850, 450)
        self.about_window = AboutWindow()
        self.graph_window = GraphWindow()
        self.setupUI()

    def setupUI(self):
        (
            left_panel,
            self.left_slider,
            self.left_body,
            self.left_temperature,
            self.left_mass,
            self.left_heat_capacity,
        ) = self.create_body_panel("Body 1", 200)

        (
            right_panel,
            self.right_slider,
            self.right_body,
            self.right_temperature,
            self.right_mass,
            self.right_heat_capacity,
        ) = self.create_body_panel("Body 2", 0)

        self.left_body.setStyleSheet(
            "background-color: rgb(255, 0, 0);"
            "border-radius: 5px;"
        )
        self.right_body.setStyleSheet(
            "background-color: rgb(0, 0, 0);"
            "border-radius: 5px;"
        )

        self.conductivity = QDoubleSpinBox()
        self.conductivity.setDecimals(2)
        self.conductivity.setRange(0.01, 10000)
        self.conductivity.setValue(1)
        self.conductivity.setSuffix(" J/(s·°C)")

        self.connection_bar = QFrame()
        self.connection_bar.setFixedHeight(25)
        self.connection_bar.setStyleSheet(
            "background-color: gray;"
        )

        self.start_stop_button = QPushButton("Start")
        self.start_stop_button.setCheckable(True)

        self.graphs_button = QPushButton("Graphs")
        self.graphs_button.clicked.connect(self.graph_window.show)
        self.about_button = QPushButton("About")
        self.about_button.clicked.connect(self.about_window.show)

        middle_panel = QVBoxLayout()
        middle_panel.addStretch()
        middle_panel.addWidget(QLabel("Conductivity"))
        middle_panel.addWidget(self.conductivity)
        middle_panel.addWidget(self.connection_bar)
        middle_panel.addStretch()
        middle_panel.addWidget(self.start_stop_button)
        middle_panel.addWidget(self.graphs_button)
        middle_panel.addWidget(self.about_button)

        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)
        main_layout.addWidget(left_panel, 2)
        main_layout.addLayout(middle_panel, 1)
        main_layout.addWidget(right_panel, 2)

    def create_body_panel(self, title, initial_temperature):
        title_label = QLabel(title)
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        slider = QSlider(Qt.Orientation.Vertical)
        slider.setRange(0, 200)
        slider.setValue(initial_temperature)

        body = QFrame()
        body.setMinimumSize(120, 200)

        temperature = QLabel(f"{initial_temperature:.3f} °C")
        temperature.setStyleSheet(
            "background-color: lightgray;"
            "padding: 6px;"
        )

        mass = QDoubleSpinBox()
        mass.setDecimals(2)
        mass.setRange(0.01, 10000)
        mass.setValue(10)
        mass.setSuffix(" kg")

        heat_capacity = QDoubleSpinBox()
        heat_capacity.setDecimals(2)
        heat_capacity.setRange(0.01, 100000)
        heat_capacity.setValue(0.4)
        heat_capacity.setSuffix(" J/(kg·°C)")

        body_layout = QHBoxLayout()
        body_layout.addWidget(slider)
        body_layout.addWidget(body)

        values_layout = QGridLayout()
        values_layout.addWidget(QLabel("Temperature"), 0, 0)
        values_layout.addWidget(temperature, 0, 1)
        values_layout.addWidget(QLabel("Mass"), 1, 0)
        values_layout.addWidget(mass, 1, 1)
        values_layout.addWidget(QLabel("Heat capacity"), 2, 0)
        values_layout.addWidget(heat_capacity, 2, 1)

        panel = QWidget()
        panel_layout = QVBoxLayout(panel)
        panel_layout.addWidget(title_label)
        panel_layout.addLayout(body_layout)
        panel_layout.addLayout(values_layout)

        return (
            panel,
            slider,
            body,
            temperature,
            mass,
            heat_capacity,
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HeatTransfer()
    window.show()
    sys.exit(app.exec())