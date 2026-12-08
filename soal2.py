# Soal 2 - Nota Pembelian Paket Praktikum

nama_paket = input("Nama paket   : ")
harga_paket = float(input("Harga paket  : "))
produk = (nama_paket, harga_paket)
jumlah = int(input("Jumlah beli  : "))

nama, harga = produk
subtotal = harga * jumlah

if subtotal >= 150000:
    diskon = 0.10 * subtotal
else:
    diskon = 0

bayar = subtotal - diskon

print("===== NOTA PEMBELIAN =====")
print(f"{'Nama Paket':<10} : {nama:<15}")
print(f"{'Jumlah':<10} : {jumlah:>15}")
print(f"{'Harga':<10} : {harga:>15.2f}")
print(f"{'Subtotal':<10} : {subtotal:>15.2f}")
print(f"{'Diskon':<10} : {diskon:>15.2f}")
print(f"{'Bayar':<10} : {bayar:>15.2f}")
