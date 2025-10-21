class Mahasiswa:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama

    def info(self):
        print(f"Mahasiswa {self.nama} - {self.nim}")

# (1) Simpan beberapa Mahasiswa dalam list
daftar_mhs = [
    Mahasiswa("230101001", "Dina"),
    Mahasiswa("230101002", "Eva"),
    Mahasiswa("230101003", "Jihan"),
    Mahasiswa("230101004", "Darian"),
    Mahasiswa("230101005", "Yaya")
]

# (2) Cetak hanya yang namanya huruf awal “D” atau “E”
print("📋 Mahasiswa dengan nama diawali huruf D atau E:")
for m in daftar_mhs:
    if m.nama[0].upper() in ['D', 'E']:
        m.info()
