# Nama : Muhamad Zahran Aprianto 
# NIM : 22615007
# Kelas : A
# Matkul : Algoritma Dan Pemograman

print("=== KARTU PESERTA PRAKTIKUM ===")

nama = input("Masukkan Nama: ")
nim = input("Masukkan NIM: ")
kelas = input("Masukkan Kelas: ")

nama = nama.strip().title()
kelas = kelas.strip().upper()

kode = kelas + "-" + nim[-3:]

print("\n=== HASIL KARTU PESERTA")
print("Nama :", nama)
print("NIM :", nim)
print("Kelas :", kelas)
print("Kode :", kode)