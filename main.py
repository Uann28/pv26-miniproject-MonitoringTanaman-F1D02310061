"""
Mini Project Pemrograman Visual
Nama  : Juan Jordan Anugrah
NIM   : F1D02310061
Topik : Smart Farming Tracker (Dashboard)
"""

import sys
import os
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QHBoxLayout, QLabel, QPushButton, QTableWidget, 
                               QTableWidgetItem, QMessageBox, QHeaderView,
                               QLineEdit, QComboBox, QFrame)
from PySide6.QtGui import QAction, QColor, QFont, QCursor
from PySide6.QtCore import Qt

# Import Modul SoC
from database import PengelolaDatabase
from dialogs import DialogFormTanaman

class AplikasiSmartFarming(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Smart Farming Tracker - Dashboard")
        self.resize(1200, 650)
        
        # Inisialisasi koneksi database
        self.db = PengelolaDatabase()
        
        # Setup UI
        self.atur_ui()
        self.muat_data()

    def buat_card(self, judul, nilai_awal, warna_bg, warna_teks):
        """Fungsi helper untuk membuat widget card ringkasan data"""
        card = QFrame()
        card.setObjectName("DashboardCard")
        layout_card = QVBoxLayout(card)
        layout_card.setContentsMargins(0, 0, 0, 0)
        layout_card.setSpacing(0)

        # Header Card
        header = QFrame()
        header.setStyleSheet(f"background-color: {warna_bg}; border-top-left-radius: 12px; border-top-right-radius: 12px;")
        layout_header = QVBoxLayout(header)
        lbl_judul = QLabel(judul)
        lbl_judul.setStyleSheet(f"color: {warna_teks}; font-weight: bold; font-size: 13px; padding: 5px;")
        layout_header.addWidget(lbl_judul)

        # Body Card
        body = QFrame()
        body.setStyleSheet("background-color: white; border-bottom-left-radius: 12px; border-bottom-right-radius: 12px;")
        layout_body = QVBoxLayout(body)
        lbl_nilai = QLabel(nilai_awal)
        lbl_nilai.setStyleSheet("color: #1e272e; font-size: 28px; font-weight: bold; padding: 10px;")
        layout_body.addWidget(lbl_nilai)

        layout_card.addWidget(header)
        layout_card.addWidget(body)
        
        return card, lbl_nilai

    def atur_ui(self):
        # Layout split (kiri untuk sidebar, kanan untuk konten)
        widget_tengah = QWidget()
        layout_utama = QHBoxLayout(widget_tengah)
        layout_utama.setContentsMargins(15, 15, 15, 15)
        layout_utama.setSpacing(20)

        # --- SIDEBAR KIRI ---
        sidebar = QFrame()
        sidebar.setObjectName("Sidebar")
        sidebar.setFixedWidth(250)
        layout_sidebar = QVBoxLayout(sidebar)
        layout_sidebar.setAlignment(Qt.AlignTop)
        layout_sidebar.setSpacing(20)
        
        lbl_logo = QLabel("🌱 Smart Farming")
        lbl_logo.setStyleSheet("font-size: 20px; font-weight: bold; color: #2E5C31;")
        layout_sidebar.addWidget(lbl_logo)

        # Identitas Mahasiswa
        frame_identitas = QFrame()
        frame_identitas.setObjectName("FrameIdentitas")
        layout_id = QVBoxLayout(frame_identitas)
        lbl_nama = QLabel("👤 Juan Jordan Anugrah")
        lbl_nama.setStyleSheet("font-weight: bold; font-size: 14px; color: #2E5C31;")
        lbl_nim = QLabel("NIM: F1D02310061")
        lbl_nim.setStyleSheet("font-size: 12px; color: #555;")
        layout_id.addWidget(lbl_nama)
        layout_id.addWidget(lbl_nim)
        layout_sidebar.addWidget(frame_identitas)

        # Tombol sidebar
        self.btn_tambah = QPushButton("+ Tambah Data Baru")
        self.btn_tambah.setObjectName("BtnAddSidebar")
        self.btn_tambah.setCursor(QCursor(Qt.PointingHandCursor))
        layout_sidebar.addWidget(self.btn_tambah)

        layout_sidebar.addStretch()

        btn_keluar = QPushButton("Keluar Aplikasi")
        btn_keluar.setObjectName("BtnKeluar")
        btn_keluar.setCursor(QCursor(Qt.PointingHandCursor))
        btn_keluar.clicked.connect(self.close)
        layout_sidebar.addWidget(btn_keluar)

        layout_utama.addWidget(sidebar)

        # --- KONTEN KANAN ---
        konten_kanan = QWidget()
        layout_konten = QVBoxLayout(konten_kanan)
        layout_konten.setContentsMargins(0, 0, 0, 0)
        layout_konten.setSpacing(20)

        # 1. Dashboard Cards
        layout_cards = QHBoxLayout()
        layout_cards.setSpacing(15)
        
        self.card1, self.lbl_val_total = self.buat_card("Total Tanaman", "0", "#70a1ff", "white") 
        self.card2, self.lbl_val_sehat = self.buat_card("Status Sehat", "0", "#2ed573", "white") 
        self.card3, self.lbl_val_perhatian = self.buat_card("Perlu Pantauan", "0", "#ffa502", "white") 
        self.card4, self.lbl_val_hama = self.buat_card("Terkena Hama", "0", "#ff4757", "white") 
        
        layout_cards.addWidget(self.card1)
        layout_cards.addWidget(self.card2)
        layout_cards.addWidget(self.card3)
        layout_cards.addWidget(self.card4)
        layout_konten.addLayout(layout_cards)

        # 2. Toolbar (search & Filter)
        layout_toolbar = QHBoxLayout()
        self.kotak_cari = QLineEdit()
        self.kotak_cari.setPlaceholderText("Search ID atau Jenis...")
        self.kotak_cari.setObjectName("SearchBar")
        self.kotak_cari.setFixedWidth(300)
        
        self.pilihan_filter = QComboBox()
        self.pilihan_filter.setObjectName("FilterBox")
        self.pilihan_filter.addItems(["Semua Status", "Sehat", "Bercak Daun", "Layu", "Hama"])
        
        layout_toolbar.addWidget(self.kotak_cari)
        layout_toolbar.addWidget(self.pilihan_filter)
        layout_toolbar.addStretch()
        layout_konten.addLayout(layout_toolbar)

        # 3. Tabel Data
        self.tabel_data = QTableWidget()
        self.tabel_data.setObjectName("MainTable")
        self.tabel_data.setColumnCount(7) 
        self.tabel_data.setHorizontalHeaderLabels(["ID TANAMAN", "JENIS", "TGL TANAM", "TINGGI", "STATUS", "CATATAN", "AKSI"])
        self.tabel_data.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tabel_data.setSelectionMode(QTableWidget.NoSelection)
        self.tabel_data.setEditTriggers(QTableWidget.NoEditTriggers)
        self.tabel_data.verticalHeader().setVisible(False)
        self.tabel_data.setShowGrid(False) 
        
        layout_konten.addWidget(self.tabel_data)
        layout_utama.addWidget(konten_kanan)
        self.setCentralWidget(widget_tengah)

        # --- SIGNAL & SLOTS ---
        self.btn_tambah.clicked.connect(self.aksi_tambah)
        self.kotak_cari.textChanged.connect(self.muat_data)
        self.pilihan_filter.currentTextChanged.connect(self.muat_data)

    def muat_data(self):
        """Mengambil data dari DB dan menampilkannya di tabel sesuai filter"""
        data_tanaman = self.db.ambil_semua_data()
        self.tabel_data.setRowCount(0)
        
        katakunci = self.kotak_cari.text().lower()
        filter_aktif = self.pilihan_filter.currentText()
        
        jml_sehat = jml_perhatian = jml_hama = baris_tabel = 0

        for data in data_tanaman:
            id_tanaman = data[0]
            status = data[4]
            
            # Update data dashboard
            if status == "Sehat":
                jml_sehat += 1
            elif status == "Hama":
                jml_hama += 1
            else:
                jml_perhatian += 1

            # Logika search dan filter
            cocok_kata = katakunci in str(data[0]).lower() or katakunci in str(data[1]).lower()
            cocok_filter = (filter_aktif == "Semua Status" or filter_aktif == status)

            if cocok_kata and cocok_filter:
                self.tabel_data.insertRow(baris_tabel)
                self.tabel_data.setRowHeight(baris_tabel, 55) 
                
                # Render kolom 1-6
                for kolom in range(6):
                    isi = data[kolom]
                    item = QTableWidgetItem(f"  {str(isi)}  ")
                    
                    # Styling untuk kolom status (Badge warna)
                    if kolom == 4: 
                        if status == "Sehat":
                            item = QTableWidgetItem("  Sehat  ")
                            item.setForeground(QColor("#2ed573"))
                        elif status == "Hama":
                            item = QTableWidgetItem("  Hama  ")
                            item.setForeground(QColor("#ff4757"))
                        else:
                            item = QTableWidgetItem(f"  {status}  ")
                            item.setForeground(QColor("#ffa502"))
                        
                        font = QFont()
                        font.setBold(True)
                        item.setFont(font)

                    # Rata tengah untuk Tanggal, Tinggi, Status
                    if kolom in [2, 3, 4]: 
                        item.setTextAlignment(Qt.AlignCenter | Qt.AlignVCenter)
                    else:
                        item.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
                        
                    self.tabel_data.setItem(baris_tabel, kolom, item)
                
                # Render kolom Aksi (Edit & Hapus) di dalam sel tabel ke-7
                widget_aksi = QWidget()
                layout_aksi = QHBoxLayout(widget_aksi)
                layout_aksi.setContentsMargins(5, 5, 5, 5)
                layout_aksi.setSpacing(10)
                
                btn_edit = QPushButton("Edit")
                btn_edit.setObjectName("BtnAksiEdit")
                btn_edit.setCursor(QCursor(Qt.PointingHandCursor))
                
                btn_hapus = QPushButton("Hapus")
                btn_hapus.setObjectName("BtnAksiHapus")
                btn_hapus.setCursor(QCursor(Qt.PointingHandCursor))
                
                # Passing parameter ID ke dalam fungsi
                btn_edit.clicked.connect(lambda checked=False, id_t=id_tanaman: self.aksi_edit_id(id_t))
                btn_hapus.clicked.connect(lambda checked=False, id_t=id_tanaman: self.aksi_hapus_id(id_t))

                layout_aksi.addStretch()
                layout_aksi.addWidget(btn_edit)
                layout_aksi.addWidget(btn_hapus)
                layout_aksi.addStretch()
                
                # Masukkan ke indeks 6 (kolom ke-7)
                self.tabel_data.setCellWidget(baris_tabel, 6, widget_aksi)
                baris_tabel += 1

        # Perbarui nilai teks di Dashboard
        self.lbl_val_total.setText(str(len(data_tanaman)))
        self.lbl_val_sehat.setText(str(jml_sehat))
        self.lbl_val_perhatian.setText(str(jml_perhatian))
        self.lbl_val_hama.setText(str(jml_hama))

    def aksi_tambah(self):
        dialog = DialogFormTanaman(self)
        if dialog.exec():
            d = dialog.ambil_data()
            sukses, pesan = self.db.simpan_tanaman(d['id'], d['jenis'], d['tanggal'], d['tinggi'], d['status'], d['catatan'])
            if sukses:
                self.muat_data()
            else:
                QMessageBox.warning(self, "Gagal", pesan)

    def aksi_edit_id(self, id_tanaman):
        data_buku = self.db.ambil_semua_data()
        data_lama = None
        for d in data_buku:
            if d[0] == id_tanaman:
                data_lama = d
                break
                
        if data_lama:
            dialog = DialogFormTanaman(self, data_edit=data_lama)
            if dialog.exec():
                d = dialog.ambil_data()
                sukses, pesan = self.db.perbarui_tanaman(d['id'], d['jenis'], d['tanggal'], d['tinggi'], d['status'], d['catatan'])
                if sukses:
                    self.muat_data()
                else:
                    QMessageBox.warning(self, "Gagal", pesan)

    def aksi_hapus_id(self, id_tanaman):
        tanya = QMessageBox.question(self, "Konfirmasi Hapus", 
                                     f"Yakin ingin menghapus data tanaman '{id_tanaman}'?", 
                                     QMessageBox.Yes | QMessageBox.No)
        if tanya == QMessageBox.Yes:
            if self.db.hapus_tanaman(id_tanaman):
                self.muat_data()
            else:
                QMessageBox.warning(self, "Gagal", "Data gagal dihapus.")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Load file QSS eksternal
    basedir = os.path.dirname(os.path.abspath(__file__))
    qss_path = os.path.join(basedir, "style.qss")

    try:
        with open(qss_path, "r") as f:
            app.setStyleSheet(f.read())
    except FileNotFoundError:
        print(f"File {qss_path} tidak ditemukan. Menggunakan tema bawaan PySide6.")

    jendela = AplikasiSmartFarming()
    jendela.show()
    sys.exit(app.exec())