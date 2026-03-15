# nama: Azizah Indriani Putri
# NIM: F1D02310041
# Kelas: D

import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QLineEdit,
    QComboBox, QVBoxLayout, QHBoxLayout, QFormLayout, QMessageBox
)
from PySide6.QtCore import Qt


class FormRegistrasi(QWidget):
    def __init__(self):
        super().__init__()
        self.setup_ui()

    def setup_ui(self):
        self.setWindowTitle("Form Biodata Mahasiswa")
        self.setFixedSize(450, 420)
        self.setStyleSheet("background-color: #f2f3f7;")

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(40, 20, 40, 20)

        form_layout = QFormLayout()
        form_layout.setSpacing(15)

        self.input_nama = QLineEdit()
        self.input_nama.setPlaceholderText("Masukkan nama lengkap")

        self.input_nim = QLineEdit()
        self.input_nim.setPlaceholderText("Masukkan NIM")

        self.input_kelas = QLineEdit()
        self.input_kelas.setPlaceholderText("Contoh: TI-2A")

        self.combo_JK = QComboBox()
        self.combo_JK.addItems([
            "-- Pilih Jenis Kelamin --",
            "Laki-laki",
            "Perempuan"
        ])

        form_layout.addRow("Nama Lengkap", self.input_nama)
        form_layout.addRow("NIM", self.input_nim)
        form_layout.addRow("Kelas", self.input_kelas)
        form_layout.addRow("Jenis Kelamin", self.combo_JK)

        input_style = """
        QLineEdit, QComboBox{
            padding:8px;
            border:1px solid #ccc;
            border-radius:6px;
            background:white;
        }
        """

        self.input_nama.setStyleSheet(input_style)
        self.input_nim.setStyleSheet(input_style)
        self.input_kelas.setStyleSheet(input_style)
        self.combo_JK.setStyleSheet(input_style)

        btn_layout = QHBoxLayout()

        self.btn_tampil = QPushButton("Tampilkan")
        self.btn_tampil.clicked.connect(self.submit)

        self.btn_reset = QPushButton("Reset")
        self.btn_reset.clicked.connect(self.reset)

        self.btn_tampil.setStyleSheet("""
        QPushButton{
            background-color:#27ae60;
            color:white;
            padding:10px;
            border-radius:6px;
        }
        QPushButton:hover{
            background-color:#219150;
        }
        """)

        self.btn_reset.setStyleSheet("""
        QPushButton{
            background-color:#e74c3c;
            color:white;
            padding:10px;
            border-radius:6px;
        }
        QPushButton:hover{
            background-color:#c0392b;
        }
        """)

        btn_layout.addWidget(self.btn_tampil)
        btn_layout.addWidget(self.btn_reset)

        self.label_hasil = QLabel("")
        self.label_hasil.setWordWrap(True)
        self.label_hasil.setStyleSheet("""
            padding:12px;
            font-size:12px;
        """)

        main_layout.addLayout(form_layout)
        main_layout.addSpacing(10)
        main_layout.addLayout(btn_layout)
        main_layout.addWidget(self.label_hasil)

        self.setLayout(main_layout)

    def submit(self):
        nama = self.input_nama.text().strip()
        nim = self.input_nim.text().strip()
        kelas = self.input_kelas.text().strip()
        jk = self.combo_JK.currentText()

        if not nama or not nim or not kelas:
            QMessageBox.warning(self, "Error", "Semua field harus diisi!")
            return

        if jk == "-- Pilih Jenis Kelamin --":
            QMessageBox.warning(self, "Error", "Pilih jenis kelamin!")
            return

        self.label_hasil.setText(
            f"DATA BIODATA\n\n"
            f"Nama : {nama}\n"
            f"NIM : {nim}\n"
            f"Kelas : {kelas}\n"
            f"Jenis Kelamin : {jk}"
        )

        self.label_hasil.setStyleSheet("""
        padding:12px;
        background:#d5f4e6;
        border-left:4px solid #27ae60;
        border-radius:5px;
        """)

    def reset(self):
        self.input_nama.clear()
        self.input_nim.clear()
        self.input_kelas.clear()
        self.combo_JK.setCurrentIndex(0)
        self.label_hasil.clear()


app = QApplication(sys.argv)
window = FormRegistrasi()
window.show()
sys.exit(app.exec())