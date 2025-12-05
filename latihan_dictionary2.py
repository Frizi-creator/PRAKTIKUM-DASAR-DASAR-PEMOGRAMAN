data_nilai = {'Franco': 98,
            'Lapu-Lapu':80,
            'Obsidia':72,
            'Lxia':62,
            'Mathilda':33,
            'Layla':0,
            }

print("----cetak all----")
print("----Data nilai :", data_nilai)
for nama, nilai in data_nilai.items():
    Ket= "Lulus" if nilai >= 60 else "Gagal"
print("Daftar Siswa :", nama,
        "Nilai Siswa :", nilai,
        "Keterangan :", Ket
        )


print("----cetak key-----")
for nama in data_nilai.keys():
    print("Daftar Hero =", nama)
    
    
print("----cetak nilai/value----")
for nilai in data_nilai.values():
    print("Nilai Hero=", nilai)

