def enkripsi(teks, key):
    hasil = ""

    for karakter in teks:
        if karakter.isalpha():

            if karakter.isupper():
                hasil += chr((ord(karakter) - 65 + key) % 26 + 65)

            else:
                hasil += chr((ord(karakter) - 97 + key) % 26 + 97)

        else:
            hasil += karakter

    return hasil


def dekripsi(teks, key):
    hasil = ""

    for karakter in teks:
        if karakter.isalpha():

            if karakter.isupper():
                hasil += chr((ord(karakter) - 65 - key) % 26 + 65)

            else:
                hasil += chr((ord(karakter) - 97 - key) % 26 + 97)

        else:
            hasil += karakter

    return hasil


while True:

    print("\n===== CAESAR CIPHER =====")
    print("1. Enkripsi")
    print("2. Dekripsi")
    print("3. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":

        pesan = input("Masukkan pesan: ")
        key = int(input("Masukkan key: "))

        hasil = enkripsi(pesan, key)

        print("Hasil Enkripsi:", hasil)

    elif pilihan == "2":

        pesan = input("Masukkan pesan: ")
        key = int(input("Masukkan key: "))

        hasil = dekripsi(pesan, key)

        print("Hasil Dekripsi:", hasil)

    elif pilihan == "3":

        print("Program selesai")
        break

    else:

        print("Pilihan tidak tersedia")