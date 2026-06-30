from PyQt6.QtCore import QTimer
from PyQt6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from device.device import Device

from ui.sidebar import Sidebar
from ui.device_page import DevicePage
from ui.files_page import FilesPage


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.device = Device()

        self.setWindowTitle("iDevice Manager")
        self.resize(1400, 800)

        root = QWidget()
        self.setCentralWidget(root)

        root_layout = QHBoxLayout(root)

        # ---------- Левая панель ----------

        self.sidebar = Sidebar()
        root_layout.addWidget(self.sidebar)

        # ---------- Правая часть ----------

        right_layout = QVBoxLayout()

        card = QFrame()

        card_layout = QVBoxLayout(card)

        self.device_name = QLabel("Поиск устройства...")
        self.device_name.setStyleSheet(
            "font-size:24px;font-weight:bold;"
        )

        self.device_status = QLabel()

        self.device_model = QLabel()

        self.device_ios = QLabel()

        card_layout.addWidget(self.device_name)
        card_layout.addWidget(self.device_status)
        card_layout.addWidget(self.device_model)
        card_layout.addWidget(self.device_ios)

        right_layout.addWidget(card)

        self.stack = QStackedWidget()

        self.stack.addWidget(DevicePage())
        self.stack.addWidget(FilesPage())

        for title in self.sidebar.pages[2:]:

            page = QWidget()

            layout = QVBoxLayout(page)

            label = QLabel(f"{title}\n\nРаздел находится в разработке.")

            label.setStyleSheet(
                "font-size:22px;"
            )

            layout.addStretch()
            layout.addWidget(label)
            layout.addStretch()

            self.stack.addWidget(page)

        right_layout.addWidget(self.stack)

        root_layout.addLayout(right_layout)

        self.sidebar.currentRowChanged.connect(
            self.stack.setCurrentIndex
        )

        self.sidebar.setCurrentRow(0)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_header)
        self.timer.start(1000)

        self.update_header()

    def update_header(self):

        if self.device.refresh():

            self.device_name.setText(
                self.device.get("DeviceName", "iPhone")
            )

            self.device_status.setText("🟢 Подключено")

            self.device_model.setText(
                f"Модель: {self.device.get('ProductType', '')}"
            )

            self.device_ios.setText(
                f"iOS: {self.device.get('ProductVersion', '')}"
            )

        else:

            self.device_name.setText(
                "iPhone не подключен"
            )

            self.device_status.setText(
                "🔴 Нет подключения"
            )

            self.device_model.setText("")
            self.device_ios.setText("")