from pathlib import Path

from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QTreeWidget,
    QTreeWidgetItem,
    QHBoxLayout,
)

from services.mount import MountService


class FilesPage(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        self.status = QLabel()

        layout.addWidget(self.status)

        buttons = QHBoxLayout()

        self.mount_button = QPushButton("Подключить")
        self.unmount_button = QPushButton("Отключить")
        self.refresh_button = QPushButton("Обновить")

        buttons.addWidget(self.mount_button)
        buttons.addWidget(self.unmount_button)
        buttons.addWidget(self.refresh_button)

        layout.addLayout(buttons)

        self.tree = QTreeWidget()
        self.tree.setColumnCount(2)
        self.tree.setHeaderLabels(["Имя", "Размер"])

        layout.addWidget(self.tree)

        self.mount_button.clicked.connect(self.mount_phone)
        self.unmount_button.clicked.connect(self.unmount_phone)
        self.refresh_button.clicked.connect(self.refresh)

        self.refresh()

    def mount_phone(self):
        MountService.mount()
        self.refresh()

    def unmount_phone(self):
        MountService.unmount()
        self.refresh()

    def refresh(self):

        self.tree.clear()

        mount = Path(MountService.mount_path())

        if not mount.exists():
            self.status.setText("🔴 Точка монтирования отсутствует")
            return

        if not MountService.is_mounted():
            self.status.setText("🟡 iPhone не подключен")
            return

        self.status.setText(f"🟢 {mount}")

        try:

            for item in sorted(mount.iterdir()):

                row = QTreeWidgetItem()

                row.setText(0, item.name)

                if item.is_dir():
                    row.setText(1, "<DIR>")
                else:
                    row.setText(1, self.format_size(item.stat().st_size))

                self.tree.addTopLevelItem(row)

        except Exception as e:
            self.status.setText(str(e))

    def format_size(self, size):

        units = ["Б", "КБ", "МБ", "ГБ"]

        value = float(size)

        for unit in units:

            if value < 1024:
                return f"{value:.1f} {unit}"

            value /= 1024

        return f"{value:.1f} ТБ"