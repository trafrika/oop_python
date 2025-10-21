# (1) Buat Ruang(kode, kapasitas)
class Ruang:
    def __init__(self, kode, kapasitas):
        self.kode = kode
        self.kapasitas = kapasitas


# (2) Buat KelasKuliah(kode_kelas, ruang)
#     dengan aturan: peserta tidak boleh melebihi ruang.kapasitas
class KelasKuliah:
    def __init__(self, kode_kelas, ruang: Ruang):
        self.kode_kelas = kode_kelas
        self.ruang = ruang
        self.peserta = []  # daftar nama MHS

    def daftar(self, nama_mhs):
        # (2a) Cek kapasitas berdasarkan ruang.kapasitas
        if len(self.peserta) >= self.ruang.kapasitas:
            print(f"❌ Ruang {self.ruang.kode} penuh ({self.ruang.kapasitas} kursi). Pendaftaran {nama_mhs} gagal.")
            return False

        # (2b) Cek nama ganda (opsional)
        if nama_mhs in self.peserta:
            print(f"⚠️ {nama_mhs} sudah terdaftar.")
            return False

        # (2c) Jika lolos, tambahkan peserta
        self.peserta.append(nama_mhs)
        print(f"✅ {nama_mhs} berhasil terdaftar di kelas {self.kode_kelas}.")
        return True

    def list_peserta(self):
        return [f"{i+1}. {nama}" for i, nama in enumerate(self.peserta)]


# Objek Ruang (no.1)
r1 = Ruang("R201", kapasitas=2)

# Objek KelasKuliah (no.2)
kls = KelasKuliah("TI23A5-PY", ruang=r1)

# Pendaftaran peserta
kls.daftar("Trafrika")
kls.daftar("Taehyung")
kls.daftar("Jungkook")  # penuh

# Menampilkan daftar peserta
print("\n📋 Daftar Peserta:")
for p in kls.list_peserta():
    print(p)
