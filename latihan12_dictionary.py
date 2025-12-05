nilai = { 'firda':89, 'inaya':100, 
        'deden':59, 'fawwaz':95}
print("\n-----Cetak valuenya saja------\n")
for skor in nilai.values():
    print("Data Nilai :", skor)
    
print("\n-----Cetak index nya saja------")\

for nama in nilai.keys():
    print("Nama siswa :", nama)

print("\n----Cetak index dan value----\n")
for nama,skor in nilai.items():
    print("Nama siswa : %s \t nilai :%i" % (nama,skor))
    
