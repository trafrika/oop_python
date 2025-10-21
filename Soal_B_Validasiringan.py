class Dosen:
    def __init__(self, nidn, nama):
        # 1. Di Dosen , pastikan nidn panjang 10 dan semua digit (boleh pakai @property atau cek di __init__ ).
        if not (nidn.isdigit() and len(nidn) == 10):
        # 2. Pesan error yang ramah jika invalid
            raise ValueError("❌ NIDN harus terdiri dari 10 digit angka!")
        
        self.nidn = nidn
        self.nama = nama

    def info(self):
        print(f"Dosen {self.nama} - {self.nidn}")


def main():
    try:
        # Data valid
        d1 = Dosen("2014053673", "Pak Handy")
        d1.info()

        # Data tidak valid (panjang salah)
        d2 = Dosen("201753", "Bu Tara")
        d2.info()

    except ValueError as e:
        print(e)


if __name__ == "__main__":
    main()
