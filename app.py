import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget, QPushButton

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # 1. Judul dan Ukuran Jendela
        self.setWindowTitle("StudyWithPySide6")
        self.setFixedSize(700, 700)

        # 2. Membuat "Widget Pusat" (seperti kanvas kosong)
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        # 3. Layouting (menyusun elemen secara vertikal)
        self.layout = QVBoxLayout(self.central_widget)

        # 4. Menambah Elemen (Label & Tombol)
        self.label = QLabel("Halo, Engineer! Siap mulai?")
        self.layout.addWidget(self.label)

        self.btn = QPushButton("Klik Saya")
        self.layout.addWidget(self.btn)
        # Taruh di sini, gunakan triple quotes (""") agar bisa menulis banyak baris
        self.setStyleSheet("""
        QMainWindow {
            background-color: #780671;
        }
        QPushButton {
            background-color: #074178;
            color: white;
            border-radius: 5px;
        }
    """)

# 5. Menjalankan Aplikasi
app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec())