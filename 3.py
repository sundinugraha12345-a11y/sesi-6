angka = int(input("Masukkan angka positif: "))

while angka < 0:
    print("angka negatif.")
    angka = int(input("Silakan masukkan angka positif: "))

print(f"Terima kasih! Anda memasukkan angka: {angka}")