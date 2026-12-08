# Soal 4 - Antrean Konsultasi Mahasiswa

antrean = [input("Antrean 1 : "), input("Antrean 2 : "), input("Antrean 3 : ")]
nama_baru = input("Nama baru      : ")
nama_prioritas = input("Nama prioritas : ")

antrean.append(nama_baru)
antrean.insert(0, nama_prioritas)
dilayani = antrean.pop(0)

print("Dilayani          :", dilayani)
print("Sisa antrean      :", antrean)
print("Jumlah tersisa    :", len(antrean))
print("Dua nama terdepan :", antrean[:2])
