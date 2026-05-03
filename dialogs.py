from PySide6.QtWidgets import (QDialog, QVBoxLayout, QFormLayout, QLineEdit, 
                               QComboBox, QDateEdit, QSpinBox, QPushButton, 
                               QHBoxLayout, QMessageBox)
from PySide6.QtCore import QDate

class DialogFormTanaman(QDialog):
    def __init__(self, parent=None, data_edit=None):
        super().__init__(parent)
        self.setWindowTitle("Form Data Tanaman")
        self.resize(400, 300)

        layout_utama = QVBoxLayout(self)
        layout_form = QFormLayout()

        # Inisialisasi 6 Field Input
        self.isian_id = QLineEdit()
        self.isian_id.setPlaceholderText("Misal: TMT-01")
        
        self.isian_jenis = QComboBox()
        self.isian_jenis.addItems(["Tomat", "Cabai", "Paprika", "Lainnya"])
        
        self.isian_tanggal = QDateEdit(QDate.currentDate())
        self.isian_tanggal.setDisplayFormat("yyyy-MM-dd")
        self.isian_tanggal.setCalendarPopup(True)
        
        self.isian_tinggi = QSpinBox()
        self.isian_tinggi.setRange(0, 500)
        self.isian_tinggi.setSuffix(" cm")
        
        self.isian_status = QComboBox()
        self.isian_status.addItems(["Sehat", "Bercak Daun", "Layu", "Hama"])
        
        self.isian_catatan = QLineEdit()
        self.isian_catatan.setPlaceholderText("Catatan/Tindakan perawatan")

        # Susun ke dalam Form Layout
        layout_form.addRow("ID Tanaman:", self.isian_id)
        layout_form.addRow("Jenis Tanaman:", self.isian_jenis)
        layout_form.addRow("Tanggal Tanam:", self.isian_tanggal)
        layout_form.addRow("Tinggi:", self.isian_tinggi)
        layout_form.addRow("Status Kesehatan:", self.isian_status)
        layout_form.addRow("Catatan/Label:", self.isian_catatan)

        layout_utama.addLayout(layout_form)

        # Setup tombol Simpan dan Batal
        layout_tombol = QHBoxLayout()
        self.tombol_simpan = QPushButton("Simpan")
        self.tombol_batal = QPushButton("Batal")
        layout_tombol.addWidget(self.tombol_simpan)
        layout_tombol.addWidget(self.tombol_batal)
        layout_utama.addLayout(layout_tombol)

        # Signals
        self.tombol_simpan.clicked.connect(self.validasi_simpan)
        self.tombol_batal.clicked.connect(self.reject)

        # Cek apakah form dibuka untuk keperluan EDIT
        self.mode_edit = False
        if data_edit:
            self.mode_edit = True
            self.isian_id.setText(data_edit[0])
            self.isian_id.setReadOnly(True)
            self.isian_jenis.setCurrentText(data_edit[1])
            
            tgl = data_edit[2].split("-")
            self.isian_tanggal.setDate(QDate(int(tgl[0]), int(tgl[1]), int(tgl[2])))
            
            self.isian_tinggi.setValue(int(data_edit[3]))
            self.isian_status.setCurrentText(data_edit[4])
            self.isian_catatan.setText(data_edit[5])

    def validasi_simpan(self):
        if not self.isian_id.text().strip():
            QMessageBox.warning(self, "Peringatan", "ID Tanaman tidak boleh kosong!")
            return
        self.accept()

    def ambil_data(self):
        return {
            "id": self.isian_id.text().strip(),
            "jenis": self.isian_jenis.currentText(),
            "tanggal": self.isian_tanggal.date().toString("yyyy-MM-dd"),
            "tinggi": self.isian_tinggi.value(),
            "status": self.isian_status.currentText(),
            "catatan": self.isian_catatan.text().strip()
        }