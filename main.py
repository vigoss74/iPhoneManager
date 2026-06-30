import sys
import subprocess

from PyQt6.QtCore import QTimer
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
)

from info import DeviceInfo


class IPhoneManager(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("iPhone Manager")
        self.resize(760, 600)

        layout = QVBoxLayout()

        self.status = QLabel("Проверка устройства...")
        layout.addWidget(self.status)

        self.table = QTableWidget()
        self.table.setColumnCount(2)
        self.table.setHorizontalHeaderLabels(["Параметр", "Значение"])
        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        layout.addWidget(self.table)

        self.btn_refresh = QPushButton("Обновить")
        self.btn_refresh.clicked.connect(self.refresh)

        layout.addWidget(self.btn_refresh)

        self.btn_open = QPushButton("Открыть iPhone")
        self.btn_open.clicked.connect(self.open_phone)

        layout.addWidget(self.btn_open)

        self.btn_unmount = QPushButton("Отключить iPhone")
        self.btn_unmount.clicked.connect(self.unmount_phone)

        layout.addWidget(self.btn_unmount)

        self.setLayout(layout)

        self.refresh()

    def refresh(self):

        info = DeviceInfo.get()

        if not info:

            self.status.setText("🔴 iPhone не подключен")
            self.table.setRowCount(0)
            return

        self.status.setText("🟢 iPhone подключен")

        self.table.setRowCount(len(info))

        for row, (key, value) in enumerate(info.items()):

            self.table.setItem(row, 0, QTableWidgetItem(key))
            self.table.setItem(row, 1, QTableWidgetItem(value))

    def open_phone(self):

        subprocess.run(["mkdir", "-p", "/home/admin/iPhone"])
        subprocess.run(["ifuse", "/home/admin/iPhone"])
        subprocess.Popen(["dolphin", "/home/admin/iPhone"])

    def unmount_phone(self):

        subprocess.run(["fusermount", "-u", "/home/admin/iPhone"])
        self.refresh()


app = QApplication(sys.argv)

window = IPhoneManager()
window.show()

sys.exit(app.exec())
