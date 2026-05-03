import sqlite3

class PengelolaDatabase:
    def __init__(self, nama_db="smart_farming.db"):
        self.koneksi = sqlite3.connect(nama_db)
        self.kursor = self.koneksi.cursor()
        self.buat_tabel()

    def buat_tabel(self):
        query = """
        CREATE TABLE IF NOT EXISTS tanaman (
            id_tanaman TEXT PRIMARY KEY,
            jenis TEXT NOT NULL,
            tanggal_tanam TEXT NOT NULL,
            tinggi INTEGER NOT NULL,
            status TEXT NOT NULL,
            catatan TEXT
        )
        """
        self.kursor.execute(query)
        self.koneksi.commit()

    def simpan_tanaman(self, id_tanaman, jenis, tanggal, tinggi, status, catatan):
        try:
            query = "INSERT INTO tanaman VALUES (?, ?, ?, ?, ?, ?)"
            self.kursor.execute(query, (id_tanaman, jenis, tanggal, tinggi, status, catatan))
            self.koneksi.commit()
            return True, "Data tanaman berhasil disimpan!"
        except sqlite3.IntegrityError:
            return False, "ID Tanaman sudah terdaftar!"
        except Exception as e:
            return False, f"Error: {str(e)}"

    def perbarui_tanaman(self, id_tanaman, jenis, tanggal, tinggi, status, catatan):
        try:
            query = """
            UPDATE tanaman 
            SET jenis=?, tanggal_tanam=?, tinggi=?, status=?, catatan=? 
            WHERE id_tanaman=?
            """
            self.kursor.execute(query, (jenis, tanggal, tinggi, status, catatan, id_tanaman))
            self.koneksi.commit()
            return True, "Data tanaman berhasil diperbarui!"
        except Exception as e:
            return False, f"Error: {str(e)}"

    def ambil_semua_data(self):
        self.kursor.execute("SELECT * FROM tanaman")
        return self.kursor.fetchall()

    def hapus_tanaman(self, id_tanaman):
        try:
            self.kursor.execute("DELETE FROM tanaman WHERE id_tanaman=?", (id_tanaman,))
            self.koneksi.commit()
            return True
        except Exception:
            return False

    def tutup(self):
        self.koneksi.close()