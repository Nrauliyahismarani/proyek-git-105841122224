
def tampilkan_menu():
    print("\n===== KALKULATOR INTERAKTIF =====")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")
    print("5. Keluar")


def penjumlahan(a, b):
    return a + b


def pengurangan(a, b):
    return a - b


def perkalian(a, b):
    return a * b


def pembagian(a, b):
    if b == 0:
        return "Error: tidak bisa membagi dengan nol"
    return a / b


def input_angka(pesan):
    while True:
        try:
            angka = float(input(pesan))
            return angka
        except ValueError:
            print("Input tidak valid. Silakan masukkan angka.")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-5): ")

        if pilihan == "1":
            angka1 = input_angka("Masukkan angka pertama: ")
            angka2 = input_angka("Masukkan angka kedua: ")
            hasil = penjumlahan(angka1, angka2)
            print(f"Hasil penjumlahan: {hasil}")

        elif pilihan == "2":
            angka1 = input_angka("Masukkan angka pertama: ")
            angka2 = input_angka("Masukkan angka kedua: ")
            hasil = pengurangan(angka1, angka2)
            print(f"Hasil pengurangan: {hasil}")

        elif pilihan == "3":
            angka1 = input_angka("Masukkan angka pertama: ")
            angka2 = input_angka("Masukkan angka kedua: ")
            hasil = perkalian(angka1, angka2)
            print(f"Hasil perkalian: {hasil}")

        elif pilihan == "4":
            angka1 = input_angka("Masukkan angka pertama: ")
            angka2 = input_angka("Masukkan angka kedua: ")
            hasil = pembagian(angka1, angka2)
            print(f"Hasil pembagian: {hasil}")

        elif pilihan == "5":
            print("Terima kasih telah menggunakan kalkulator.")
            break

        else:
            print("Pilihan tidak tersedia. Silakan pilih menu 1-5.")


if __name__ == "__main__":
    main()
