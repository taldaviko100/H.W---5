import os
from PySide6.QtWidgets import (QComboBox, QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget)
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure

class GraphWindow(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.setWindowTitle("Heat Transfer - Graphs")
        self.resize(700, 450)
        self.setupUI()
        
    def setupUI(self):
        self.body_combo = QComboBox()
        self.body_combo.addItems(["Body 1", "Body 2"])

        self.draw_button = QPushButton("Draw")
        self.clear_button = QPushButton("Clear")
        self.export_button = QPushButton("Export to CSV")
        self.export_button.clicked.connect(self.export_to_csv)

        self.draw_button.clicked.connect(self.draw_graph)
        self.clear_button.clicked.connect(self.clear_graph)

        self.figure = Figure(layout="constrained")
        self.canvas = FigureCanvasQTAgg(self.figure)
        self.axes = self.figure.add_subplot(111)

        self.axes.set_xlabel("Time (s)")
        self.axes.set_ylabel("Temperature (°C)")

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
        main_layout.addWidget(self.canvas, 1)
        main_layout.addLayout(controls_panel)

    def draw_graph(self):
        if len(self.main_window.time_history) == 0:
            return

        if self.body_combo.currentIndex() == 0:
            temperatures = self.main_window.body1_temp_history
            body_name = "Body 1"
            line_color = "red"
        else:
            temperatures = self.main_window.body2_temp_history
            body_name = "Body 2"
            line_color = "blue"

        self.axes.plot(self.main_window.time_history, temperatures, label=body_name, color=line_color,)
        self.axes.legend()
        self.canvas.draw()

    def clear_graph(self):
        self.axes.clear()
        self.axes.set_xlabel("Time (s)")
        self.axes.set_ylabel("Temperature (°C)")
        self.canvas.draw()

    def export_to_csv(self):
        if len(self.main_window.time_history) == 0:
            return

        with open("heat_transfer_results.csv", "w") as f:
            f.write("Time (s),Body 1 Temperature (C),Body 2 Temperature (C)\n")

            for index in range(len(self.main_window.time_history)):
                time = self.main_window.time_history[index]
                temperature1 = self.main_window.body1_temp_history[index]
                temperature2 = self.main_window.body2_temp_history[index]

                f.write(f"{time},{temperature1},{temperature2}\n")
        os.startfile("heat_transfer_results.csv")