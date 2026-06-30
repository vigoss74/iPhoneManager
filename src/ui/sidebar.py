from PyQt6.QtWidgets import QListWidget, QListWidgetItem


class Sidebar(QListWidget):

    def __init__(self):
        super().__init__()

        self.setMaximumWidth(220)

        self.pages = [
            "📱 Device",
            "📁 Files",
            "🖼 Photos",
            "🎵 Ringtones",
            "💾 Backup",
            "📊 Storage",
            "📋 Logs",
            "🧰 Diagnostics",
            "⚙ Settings",
        ]

        for page in self.pages:
            self.addItem(QListWidgetItem(page))