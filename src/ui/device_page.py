from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
)

from device.device import Device


class DevicePage(QWidget):

    def __init__(self):
        super().__init__()

        self.device = Device()

        layout = QVBoxLayout(self)

        self.table = QTableWidget()

        self.table.setColumnCount(2)

        self.table.setHorizontalHeaderLabels([
            "Параметр",
            "Значение"
        ])

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        layout.addWidget(self.table)

        self.refresh()

    def refresh(self):

        if not self.device.refresh():

            self.table.setRowCount(1)

            self.table.setItem(
                0,
                0,
                QTableWidgetItem("Статус")
            )

            self.table.setItem(
                0,
                1,
                QTableWidgetItem("iPhone не подключен")
            )

            return

        info = self.device.info

        rows = [
            ("Имя", info.get("DeviceName", "")),
            ("Модель", info.get("ProductType", "")),
            ("iOS", info.get("ProductVersion", "")),
            ("Серийный номер", info.get("SerialNumber", "")),
            ("UDID", info.get("UniqueDeviceID", "")),
            ("IMEI", info.get("InternationalMobileEquipmentIdentity", "")),
            ("IMEI 2", info.get("InternationalMobileEquipmentIdentity2", "")),
            ("Bluetooth", info.get("BluetoothAddress", "")),
            ("Wi-Fi", info.get("WiFiAddress", "")),
            ("Регион", info.get("RegionInfo", "")),
            ("Часовой пояс", info.get("TimeZone", "")),
            ("Версия модема", info.get("BasebandVersion", "")),
        ]

        self.table.setRowCount(len(rows))

        for row, (key, value) in enumerate(rows):

            self.table.setItem(
                row,
                0,
                QTableWidgetItem(key)
            )

            self.table.setItem(
                row,
                1,
                QTableWidgetItem(value)
            )