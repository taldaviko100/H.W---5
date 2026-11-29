import sys
from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (QApplication, QDoubleSpinBox, QFrame, QGridLayout, QHBoxLayout, QLabel, QPushButton, QSlider, QVBoxLayout, QWidget,)
from AboutWindow import AboutWindow
from GraphWindow import GraphWindow
from Body import Body 

class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Heat Transfer")
        self.resize(850, 450)
        self.about_window = AboutWindow()
        self.graph_window = GraphWindow(self)
        self.time_step = 0.01
        self.time = 0

        self.left_temperature_value = 200.0
        self.right_temperature_value = 0.0

        self.time_history = []
        self.body1_temp_history = []
        self.body2_temp_history = []

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.timer_method)

        self.setupUI()

    def setupUI(self):
        (left_panel, self.left_slider, self.left_body, self.left_temperature, self.left_mass, self.left_heat_capacity,) = self.create_body_panel("Body 1", 200)
        (right_panel, self.right_slider, self.right_body, self.right_temperature, self.right_mass, self.right_heat_capacity,) = self.create_body_panel("Body 2", 0)

        self.left_body.setStyleSheet("background-color: rgb(255, 0, 0);" "border-radius: 5px;")
        self.right_body.setStyleSheet("background-color: rgb(0, 0, 0);" "border-radius: 5px;")

        self.conductivity = QDoubleSpinBox()
        self.conductivity.setDecimals(2)
        self.conductivity.setRange(0.01, 5)
        self.conductivity.setValue(1)
        self.conductivity.setSuffix(" J/(s·°C)")

        self.connection_bar = QFrame()
        self.connection_bar.setFixedHeight(25)
        self.connection_bar.setStyleSheet("background-color: gray;")

        self.start_stop_button = QPushButton("Start")
        self.start_stop_button.setCheckable(True)
        self.start_stop_button.toggled.connect(self.start_stop_button_method)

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

        self.left_slider.valueChanged.connect(self.left_temperature_changed)
        self.right_slider.valueChanged.connect(self.right_temperature_changed)

    def left_temperature_changed(self):
        temperature = self.left_slider.value()
        self.left_temperature_value = temperature
        self.left_temperature.setText(f"{temperature:.3f} °C")

        red = int(temperature * 255 / 200)
        self.left_body.setStyleSheet(f"background-color: rgb({red}, 0, 0);" "border-radius: 5px;")

    def right_temperature_changed(self):
        temperature = self.right_slider.value()
        self.right_temperature_value = temperature
        self.right_temperature.setText(f"{temperature:.3f} °C")

        red = int(temperature * 255 / 200)
        self.right_body.setStyleSheet(f"background-color: rgb({red}, 0, 0);" "border-radius: 5px;")

    def start_stop_button_method(self, checked):
        self.left_slider.setEnabled(not checked)
        self.right_slider.setEnabled(not checked)

        self.left_mass.setEnabled(not checked)
        self.right_mass.setEnabled(not checked)

        self.left_heat_capacity.setEnabled(not checked)
        self.right_heat_capacity.setEnabled(not checked)

        self.conductivity.setEnabled(not checked)
        if checked:
            self.body1 = Body(self.left_mass.value(), self.left_heat_capacity.value(), self.left_temperature_value,)
            self.body2 = Body(self.right_mass.value(), self.right_heat_capacity.value(), self.right_temperature_value,)

            self.time = 0
            self.time_history = [self.time]
            self.body1_temp_history = [self.body1.temperature]
            self.body2_temp_history = [self.body2.temperature]

            self.start_stop_button.setText("Stop")
            self.timer.start(10)
        else:
            self.timer.stop()
            self.start_stop_button.setText("Start")

    def timer_method(self):
        temperature1 = self.body1.temperature
        temperature2 = self.body2.temperature
        conductivity = self.conductivity.value()

        current1 = conductivity * (temperature2 - temperature1)
        current2 = conductivity * (temperature1 - temperature2)

        heat1 = current1 * self.time_step
        heat2 = current2 * self.time_step

        new_temperature1 = self.body1.add_heat(heat1)
        new_temperature2 = self.body2.add_heat(heat2)

        self.time = self.time + self.time_step

        self.time_history.append(self.time)
        self.body1_temp_history.append(new_temperature1)
        self.body2_temp_history.append(new_temperature2)

        self.left_slider.setValue(int(new_temperature1))
        self.right_slider.setValue(int(new_temperature2))

        self.left_temperature_value = new_temperature1
        self.right_temperature_value = new_temperature2

        self.left_temperature.setText(f"{new_temperature1:.3f} °C")
        self.right_temperature.setText(f"{new_temperature2:.3f} °C")

        left_red = int(new_temperature1 * 255 / 200)
        right_red = int(new_temperature2 * 255 / 200)

        self.left_body.setStyleSheet(f"background-color: rgb({left_red}, 0, 0); " "border-radius: 5px;")
        self.right_body.setStyleSheet(f"background-color: rgb({right_red}, 0, 0); " "border-radius: 5px;")

    def closeEvent(self, event):
        self.timer.stop()
        self.graph_window.close()
        self.about_window.close()

    def create_body_panel(self, title, initial_temperature):
        title_label = QLabel(title)
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        slider = QSlider(Qt.Orientation.Vertical)
        slider.setRange(0, 200)
        slider.setValue(initial_temperature)

        body = QFrame()
        body.setMinimumSize(120, 200)

        temperature = QLabel(f"{initial_temperature:.3f} °C")
        temperature.setStyleSheet("background-color: lightgray;" "padding: 6px;")

        mass = QDoubleSpinBox()
        mass.setDecimals(2)
        mass.setRange(1, 10000)
        mass.setValue(10)
        mass.setSuffix(" kg")

        heat_capacity = QDoubleSpinBox()
        heat_capacity.setDecimals(2)
        heat_capacity.setRange(0.10, 100000)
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

        return (panel, slider, body, temperature, mass, heat_capacity,)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HeatTransfer()
    window.show()
    sys.exit(app.exec())