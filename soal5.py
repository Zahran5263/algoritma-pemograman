# Soal 5 - Arsip Peserta Praktikum

peserta_awal = [input("Peserta 1 : "), input("Peserta 2 : "), input("Peserta 3 : ")]
peserta_baru = input("Peserta baru : ")

teks_awal = "\n".join(peserta_awal) + "\n"

# Tulis data awal (mode w)
with open("peserta_praktikum.txt", "w", encoding="utf-8") as file:
    file.write(teks_awal)

# Tambah peserta baru (mode a)
with open("peserta_praktikum.txt", "a", encoding="utf-8") as file:
    file.write(peserta_baru + "\n")

# Baca dan tampilkan isi file (mode r)
with open("peserta_praktikum.txt", "r", encoding="utf-8") as file:
    isi = file.read()

print(isi, end="")
