perpustakaan = [
    ["B001", "Pemrograman Python", "John Doe", 2020],
    ["B002", "Data Science dengan Python", "Jane Smith", 2021],
    ["B003", "Algoritma dan Struktur Data", "Budi Santoso", 2018],
    ["B004", "Basis Data Relasional", "Siti Rahma", 2017],
    ["B005", "Belajar Machine Learning", "Jane Smith", 2022]
]

def create(data):
    print("\n==================================")
    print("|          TAMBAH BUKU           |")
    print("==================================")
    id_buku = input("Masukkan ID Buku: ")

    for buku in data:
        if buku[0] == id_buku:
            print("ID Buku sudah ada.")
            return

    judul_buku = input("Masukkan Judul Buku: ")
    penulis_buku = input("Masukkan Penulis Buku: ")

    while True:
        try:
            tahun_terbit = int(input("Masukkan Tahun Terbit: "))
            break
        except (ValueError, ZeroDivisionError):
            print("Tahun terbit harus berupa angka dan tidak boleh kosong.")

        buku_baru = [id_buku, judul_buku, penulis_buku, tahun_terbit]
        data.append(buku_baru)
        print("\n==================================")
        print("|    BUKU BERHASIL DITAMBAHKAN   |")
        print("==================================")

def read(data):
    if not data:
        print("\n==================================")
        print("|       TIDAK ADA BUKU           |")
        print("==================================")

    print("=" * 74)
    print(f"| {'ID Buku':<10} | {'Judul Buku':<30} | {'Penulis':<22} | {'Tahun Terbit':<5} |")
    print("=" * 75)

    for buku in data:
        print(f"| {buku[0]:<10} | {buku[1]:<30} | {buku[2]:<22} | {buku[3]:<5} |")
    print("=" * 75)

def update(data):
    print("\n==================================")
    print("|          UPDATE BUKU           |")
    print("==================================")
    id_buku = input("Masukkan ID Buku yang ingin diupdate: ")

    for buku in data:
        if buku[0] == id_buku:
            judul_buku = input("Masukkan Judul Buku baru: ")
            penulis_buku = input("Masukkan Penulis Buku baru: ")

            while True:
                try:
                    tahun_terbit = int(input("Masukkan Tahun Terbit baru: "))
                    break
                except (ValueError, ZeroDivisionError):
                    print("Tahun terbit harus berupa angka dan tidak boleh kosong.")

            buku[1] = judul_buku
            buku[2] = penulis_buku
            buku[3] = tahun_terbit
            print("\n=================================")
            print("|     Buku berhasil diupdate     |")
            print("==================================")
            return

    print("ID Buku tidak ditemukan.")

def delete(data):
    print("\n==================================")
    print("|           HAPUS BUKU           |")
    print("==================================")
    id_buku = input("Masukkan ID Buku yang ingin dihapus: ")

    for buku in data:
        if buku[0] == id_buku:
            data.remove(buku)
            print("\n==================================")
            print("|     Buku berhasil dihapus      |")
            print("==================================")
            return

    print("ID Buku tidak ditemukan.")

def sorting(data):
    print("\n==================================")
    print("|          URUTKAN BUKU          |")
    print("==================================")

    if not data:
        print("Data perpustakaan masing kosong.")
        return
    
    print("\n==================================")
    print("|    URUTKAN BUKU BERDASARKAN     |")
    print("==================================")
    print("|     1. Judul Buku               |")
    print("|     2. Penulis Buku             |")
    print("|     3. Tahun Terbit Buku        |")
    print("==================================")

    try:
        pilihan = int(input("Masukkan pilihan (1-3): "))
    except (ValueError, ZeroDivisionError):
        print("Pilihan harus berupa angka dan tidak boleh kosong.")
        return

    hasil = data[:]

    jumlah = len(hasil)
    for i in range(jumlah - 1):
        for j in range(jumlah - 1 - i):
            kiri = hasil[j]
            kanan = hasil[j + 1][pilihan]

            if pilihan != 3:
                kiri = kiri.lower()
                kanan = kanan.lower()

            if kiri > kanan:
                hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]

            print("\nHasil pengurutan: (dari yang terkecil ke terbesar)")
            read(hasil)

def searching(data):
    print("\n==================================")
    print("|           CARI BUKU            |")
    print("==================================")

    if not data:
        print("Data perpustakaan masih kosong.")
        return

    kata_kunci = input("Masukkan kata kunci pencarian: ").strip().lower()
    
    if kata_kunci == "":
        print("Kata kunci pencarian tidak boleh kosong.")
        return

    hasil = []

    for buku in data:
        if (kata_kunci in buku[0].lower()
            or kata_kunci in buku[1].lower()
            or kata_kunci in buku[2].lower()):
            hasil.append(buku)

    if len(hasil) > 0:
        print(f"\nDitemukan {len(hasil)} buku:")
        read(hasil)
    else:
        print("Tidak ada buku yang ditemukan dengan kata kunci tersebut.")

def main():
        while True:
            print("\n==================================")
            print("|          PERPUSTAKAAN          |")
            print("==================================")
            print("| 1. Tambah Buku                 |")
            print("| 2. Lihat Daftar Buku           |")
            print("| 3. Update Buku                 |")
            print("| 4. Hapus Buku                  |")
            print("| 5. Urutkan Buku                |")
            print("| 6. Cari Buku                   |")
            print("| 7. Keluar                      |")
            print("==================================")
    
            try:
                pilihan = int(input("Masukkan pilihan (1-7): "))
            except (ValueError, ZeroDivisionError):
                print("Pilihan harus berupa angka dan tidak boleh kosong.")
                continue

            if pilihan == 1:
                create(perpustakaan)
            elif pilihan == 2:
                read(perpustakaan)
            elif pilihan == 3:
                update(perpustakaan)
            elif pilihan == 4:
                delete(perpustakaan)
            elif pilihan == 5:
                sorting(perpustakaan)
            elif pilihan == 6:
                searching(perpustakaan)
            elif pilihan == 7:
                print("Terima kasih telah menggunakan program ini.")
                break
            else:
                print("Pilihan tidak valid. Silakan pilih antara 1 hingga 7.")
                continue

            input("\nTekan Enter untuk kembali ke menu utama...")

if  __name__ == "__main__":
    main()