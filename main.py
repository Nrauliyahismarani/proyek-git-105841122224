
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


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-5): ")

        if pilihan == "1":
            angka1 = float(input("Masukkan angka pertama: "))
            angka2 = float(input("Masukkan angka kedua: "))
            hasil = penjumlahan(angka1, angka2)
            print(f"Hasil penjumlahan: {hasil}")

        elif pilihan == "2":
            angka1 = float(input("Masukkan angka pertama: "))
            angka2 = float(input("Masukkan angka kedua: "))
            hasil = pengurangan(angka1, angka2)
            print(f"Hasil pengurangan: {hasil}")

        elif pilihan == "3":
            print("Menu perkalian dipilih.")

        elif pilihan == "4":
            print("Menu pembagian dipilih.")

        elif pilihan == "5":
            print("Terima kasih telah menggunakan kalkulator.")
            break

        else:
            print("Pilihan tidak tersedia. Silakan pilih menu 1-5.")


if __name__ == "__main__":
    main()
