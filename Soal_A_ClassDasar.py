# Latihan A — Kelas Dasar

#1.  . Buat Dosen(nidn, nama) dan method info() yang print("Dosen <nama> - <nidn>")
class Dosen:
    def __init__(self, nidn, nama):
        self.nidn = nidn
        self.nama = nama

    def info(self):
        print(f"Dosen {self.nama} - {self.nidn}")


#2. Membuat 2 objek dan memanggil method info()
dosen1 = Dosen("201453673", "Pak Handy")
dosen2 = Dosen("201753", "Bu Tara")

# Memanggil method info() untuk masing-masing objek
dosen1.info()
dosen2.info()

