nama = input("Nama Siswa\t: ")
matpel = str(input("Mata Pelajaran\t: "))
nilai = float(input("Nilai\t\t: "))
#touple & list
ket = ('Gagal', 'lulus')[nilai >=60]
#cetak format print
print("Nama Siswa\t: %s"
    "\nMata Perlajaran\t: %s"
    "\nNilai\t\t: %2f"
    "\nKeterangan\t: %s"
    %(nama,matpel,nilai,ket)
    )

#latihan 2


