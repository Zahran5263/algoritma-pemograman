# Soal 3 - Rekap Nilai Praktikum

print("Mahasiswa ke-1")
mhs1 = (input("Nama  : "), float(input("Tugas : ")), float(input("Kuis  : ")))
print("Mahasiswa ke-2")
mhs2 = (input("Nama  : "), float(input("Tugas : ")), float(input("Kuis  : ")))
print("Mahasiswa ke-3")
mhs3 = (input("Nama  : "), float(input("Tugas : ")), float(input("Kuis  : ")))
data = [mhs1, mhs2, mhs3]

total = 0

print(f"{'Nama':<10}{'Tugas':>8}{'Kuis':>8}{'Akhir':>8}")

for nama, tugas, kuis in data:
    akhir = 0.60 * tugas + 0.40 * kuis
    total = total + akhir
    print(f"{nama:<10}{tugas:>8.2f}{kuis:>8.2f}{akhir:>8.2f}")

rata = total / len(data)
print(f"Rata-rata nilai akhir kelas: {rata:.2f}")
