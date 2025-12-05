# latihan fungsi untuk mengetahui suhu
def infosuhu():
    lokasi = input('Masukkan Lokasi Anda \t: ')
    suhu = int(input('Masukkan Suhu Saat Ini\t: '))
    
    # buat fungsi untuk mengetahui status suhu
    def status():
        if (suhu <= 0): 
            kondisi = 'Beku'
        elif (suhu > 0 and suhu <= 16): 
            kondisi = 'Dingin'
        elif (suhu > 16 and suhu <= 20): 
            kondisi = 'Sejuk'
        elif (suhu > 20 and suhu <= 30): 
            kondisi = 'Normal'
        else:
            kondisi = 'Panas'
        return kondisi
    
    #--------cetak populasi data---------
    print('\n\n-------Informasi Suhu----------'
    '\nLokasi\t:', lokasi,
    '\nSuhu\t:', suhu,
    '\nKondisi\t:', status()
    )

#jalankan program
print('\n\n---------Informasi Suhu di suatu Daerah----------')
infosuhu()