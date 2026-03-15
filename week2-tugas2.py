# nama: Azizah Indriani Putri
# NIM: F1D02310041
# Kelas: D

import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton,
    QLineEdit, QVBoxLayout, QHBoxLayout, QMessageBox
)
from PySide6.QtCore import Qt


class KonversiSuhu(QWidget):
    def __init__(self):
        super().__init__()
        self.setup_ui()

    def setup_ui(self):
        self.setWindowTitle("Konversi Suhu")
        self.setFixedSize(420, 330)
        self.setStyleSheet("background-color:#e9ecef;")

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(25, 20, 25, 20)
        main_layout.setSpacing(15)

        judul = QLabel("KONVERSI SUHU")
        judul.setAlignment(Qt.AlignCenter)
        judul.setStyleSheet("""
        background:#3f8fc5;
        color:white;
        font-size:16px;
        font-weight:bold;
        padding:10px;
        border-radius:6px;
        """)

        label_input = QLabel("Masukkan Suhu (Celsius):")

        self.input_suhu = QLineEdit()
        self.input_suhu.setPlaceholderText("Masukkan suhu...")
        self.input_suhu.setStyleSheet("""
        QLineEdit{
            padding:8px;
            border:2px solid #4CAF50;
            border-radius:6px;
            background:white;
        }
        """)

        btn_layout = QHBoxLayout()

        self.btn_f = QPushButton("Fahrenheit")
        self.btn_k = QPushButton("Kelvin")
        self.btn_r = QPushButton("Reamur")

        tombol_style = """
        QPushButton{
            background:#3f8fc5;
            color:white;
            padding:8px;
            border-radius:6px;
        }
        QPushButton:hover{
            background:#3377a5;
        }
        """

        self.btn_f.setStyleSheet(tombol_style)
        self.btn_k.setStyleSheet(tombol_style)
        self.btn_r.setStyleSheet(tombol_style)

        btn_layout.addWidget(self.btn_f)
        btn_layout.addWidget(self.btn_k)
        btn_layout.addWidget(self.btn_r)

        self.label_hasil = QLabel("Hasil Konversi:")
        self.label_hasil.setAlignment(Qt.AlignLeft)

        self.box_hasil = QLabel("")
        self.box_hasil.setWordWrap(True)
        self.box_hasil.setStyleSheet("""
        background:#cfe2f3;
        padding:15px;
        border-left:4px solid #1f4e79;
        border-radius:6px;
        """)

        self.btn_f.clicked.connect(self.konversi_f)
        self.btn_k.clicked.connect(self.konversi_k)
        self.btn_r.clicked.connect(self.konversi_r)

        main_layout.addWidget(judul)
        main_layout.addWidget(label_input)
        main_layout.addWidget(self.input_suhu)
        main_layout.addLayout(btn_layout)
        main_layout.addWidget(self.label_hasil)
        main_layout.addWidget(self.box_hasil)

        self.setLayout(main_layout)

    def ambil_suhu(self):
        try:
            return float(self.input_suhu.text())
        except:
            QMessageBox.warning(self, "Error", "Masukkan angka yang valid!")
            return None

    def konversi_f(self):
        c = self.ambil_suhu()
        if c is None:
            return
        f = (c * 9/5) + 32
        self.box_hasil.setText(f"{c} Celsius = {f:.2f} Fahrenheit")

    def konversi_k(self):
        c = self.ambil_suhu()
        if c is None:
            return
        k = c + 273.15
        self.box_hasil.setText(f"{c} Celsius = {k:.2f} Kelvin")

    def konversi_r(self):
        c = self.ambil_suhu()
        if c is None:
            return
        r = c * 4/5
        self.box_hasil.setText(f"{c} Celsius = {r:.2f} Reamur")


app = QApplication(sys.argv)
window = KonversiSuhu()
window.show()
sys.exit(app.exec())