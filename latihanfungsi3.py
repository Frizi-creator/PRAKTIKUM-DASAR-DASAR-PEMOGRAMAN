# membuat fungsi hitung untuk menghitung gaji karyawan
def hitunggaji():
    nama = input('Masukkan Nama Anda \t: ')
    jabatan = input('Masukkan Jabatan Anda \t: ')
    agama = input('Masukkan Agama Anda \t: ')
    jumlah = int(input('Masukkan Jumlah Anak \t: '))

    # menentukan gaji pokok (normalisasi jabatan ke huruf kecil)
    def gajipokok():
        gaji_map = {
            'manager': 15000000,
            'asisten': 10000000,
            'kepala bagian': 7000000,
            'staff': 4000000
        }
        return gaji_map.get(jabatan.strip().lower(), 0)

    # Tunjangan anak (maksimum 3 anak)
    persen = 0.1
    anak_berhak = min(max(jumlah, 0), 3)
    tunjangan = gajipokok() * persen * anak_berhak if anak_berhak > 0 else 0

    # menentukan zakat profesi
    gaji_kotor = gajipokok() + tunjangan
    zakat = 0.025 * gaji_kotor if gaji_kotor >= 1000000 and agama.strip().lower() == "islam" else 0

    take_home = gaji_kotor - zakat

    #--------cetak populasi data---------
    print('\n\n-------Informasi Gaji Karyawan----------')
    print('Nama\t\t\t:', nama)
    print('Jabatan\t\t:', jabatan)
    print('Agama\t\t\t:', agama)
    print('Jumlah Anak\t:', jumlah)
    print('Gaji Pokok\t:', gajipokok())
    print('Tunjangan Keluarga\t:', int(tunjangan))
    print('Zakat Profesi\t:', int(zakat))
    print('Take Home Pay\t:', int(take_home))


# Jalankan Program
print('\n\n---------Hitung Gaji Karyawan----------')
hitunggaji()