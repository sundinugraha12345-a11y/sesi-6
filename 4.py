total = 0
jumlah_data = 5

for i in range(jumlah_data):
    angka = int(input(f"Masukkan nilai ke-{i+1}: "))
    total += angka  
rata_rata = total / jumlah_data

print("-" * 30)
print(f"Total Nilai: {total}")
print(f"Rata-rata  : {rata_rata}")