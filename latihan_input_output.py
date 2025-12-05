print ('----------Luas Bidang----------')

print ('Pilih Bidang:\n1.Lingkaran\n2.Segitiga\n3.Persegi Panjang')

pilihan = int(input("Pilih Nomor Bidang : "))

if pilihan == 1:
    bidang = "Lingkaran"
    jari2 = float(input("Masukkan Jari-jari Lingkaran: "))
    luas = 3.14 * jari2 * jari2
    print("Bidang %s dengan jari-jari %.2f luasnya %.2f" % (bidang, jari2, luas))
elif pilihan == 2:
    bidang = "Segitiga"
    alas = float(input("Masukkan Alas Segitiga: "))
    tinggi = float(input("Masukkan Tinggi Segitiga: "))
    luas = 0.5 * alas * tinggi
    print("Bidang %s dengan alas %.2f dan tinggi %.2f luasnya %.2f" % (bidang, alas, tinggi, luas))
elif pilihan == 3:
    bidang = "Persegi Panjang"
    p = float(input("Masukkan Panjang Persegi Panjang: "))
    l = float(input("Masukkan Lebar Persegi Panjang: "))
    luas = p*l
    print(f"Bidang {bidang} dengan panjang {p} dan lebar {l} luasnya = {luas}")
else : print("No. Bidang tidak ada")