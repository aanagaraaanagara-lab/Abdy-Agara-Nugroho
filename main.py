# Menyimpan seluruh data mahasiswa
data = []

def data_mahasiswa():
    nama = input("Masukkan nama mahasiswa: ").strip()

    if nama == "":
        print("Nama tidak boleh kosong!")
        return

    try:
        nilai = float(input("Masukkan nilai mahasiswa: "))
    except ValueError:
        print("Nilai harus berupa angka!")
        return

    if nilai < 0 or nilai > 100:
        print("Nilai harus antara 0 sampai 100!")
        return

    mahasiswa = {
        "nama": nama,
        "nilai": nilai
    }

    data.append(mahasiswa)

    print("Data mahasiswa berhasil ditambahkan!")



def penentuan_grade(nilai):
    if nilai >= 85:
        return "A"
    elif nilai >= 75:
        return "B"
    elif nilai >= 65:
        return "C"
    else:
        return "D"



def hitung_rata_rata(nilai):
    if len(nilai) == 0:
        return 0

    return sum(nilai) / len(nilai)



def semua_data():
    if len(data) == 0:
        print("Belum ada data mahasiswa!")
        return

    print("\n========== DATA MAHASISWA ==========")

    for mahasiswa in data:
        nama = mahasiswa["nama"]
        nilai = mahasiswa["nilai"]
        grade = penentuan_grade(nilai)

        print(f"Nama  : {nama}")
        print(f"Nilai : {nilai}")
        print(f"Grade : {grade}")
        print("-----------------------------------")



def perolehan_ranking():
    if len(data) == 0:
        print("Belum ada data mahasiswa!")
        return

    ranking = sorted(
        data,
        key=lambda mahasiswa: mahasiswa["nilai"],
        reverse=True
    )

    print("\n========== RANKING MAHASISWA ==========")

    for urutan, mahasiswa in enumerate(ranking, start=1):
        print(
            f"{urutan}. {mahasiswa['nama']} - "
            f"Nilai: {mahasiswa['nilai']}"
        )



def hasil_kelulusan():
    if len(data) == 0:
        print("Belum ada data mahasiswa!")
        return

    print("\n========== HASIL KELULUSAN ==========")

    for mahasiswa in data:
        if mahasiswa["nilai"] >= 75:
            status = "LULUS"
        else:
            status = "TIDAK LULUS"

        print(f"{mahasiswa['nama']} : {status}")



def simpan_data():
    if len(data) == 0:
        print("Tidak ada data yang dapat disimpan!")
        return

    with open("data_mahasiswa.txt", "w", encoding="utf-8") as file:
        for mahasiswa in data:
            file.write(
                f"{mahasiswa['nama']}|{mahasiswa['nilai']}\n"
            )

    print("Data berhasil disimpan ke file TXT!")



def baca_data():
    try:
        with open("data_mahasiswa.txt", "r", encoding="utf-8") as file:
            data.clear()

            for baris in file:
                nama, nilai = baris.strip().split("|")

                mahasiswa = {
                    "nama": nama,
                    "nilai": float(nilai)
                }

                data.append(mahasiswa)

        if len(data) == 0:
            print("File tidak memiliki data!")
        else:
            print("Data berhasil dibaca!")

    except FileNotFoundError:
        print("File data_mahasiswa.txt belum tersedia!")


def menu_utama():
    while True:
        print("\n================================")
        print("     REKAP NILAI MAHASISWA")
        print("================================")
        print("1. Input Data Mahasiswa")
        print("2. Tampilkan Semua Data")
        print("3. Hitung Rata-rata Nilai")
        print("4. Tampilkan Ranking")
        print("5. Hasil Kelulusan")
        print("6. Simpan Data")
        print("7. Baca Data")
        print("8. Keluar")
        print("================================")

        pilihan = input("Pilih menu (1-8): ")

        if pilihan == "1":
            data_mahasiswa()

        elif pilihan == "2":
            semua_data()

        elif pilihan == "3":
            nilai = [mahasiswa["nilai"] for mahasiswa in data]
            rata_rata = hitung_rata_rata(nilai)
            print(f"Rata-rata nilai mahasiswa: {rata_rata:.2f}")

        elif pilihan == "4":
            perolehan_ranking()

        elif pilihan == "5":
            hasil_kelulusan()

        elif pilihan == "6":
            simpan_data()

        elif pilihan == "7":
            baca_data()

        elif pilihan == "8":
            print("Terima kasih telah menggunakan program!")
            break

        else:
            print("Pilihan tidak valid! Silakan coba lagi.")


# Menjalankan program
if __name__ == "__main__":
    menu_utama()
