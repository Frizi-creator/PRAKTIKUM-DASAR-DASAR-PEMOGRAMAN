nama = str(input ('masukan nama pegawai \t:'))
jabatan = str(input ('masukan jabatan \t:'))
agama = str(input ('masukan agama \t\t:'))
status = str(input ('masukan status \t\t:'))

#hitung gaji
if jabatan == 'Manager' : gapok = 15000000
elif jabatan == 'Asisten Manager': gapok = 10000000
elif jabatan == 'Supervisor': gapok = 7000000
elif jabatan == 'Staff': gapok = 4000000
else : gapok = 0

#tunjab
tunjab = 0.3 * gapok

#BPJS
bpjs = 0.1 * gapok

#tunkel
tunkel = (0, 0.1 * gapok) [status == 'Menikah']

#gaji kotor
gator = gapok + tunjab + bpjs + tunkel

#zakat
zakat = (0, 0.025 * gator)[agama == 'Islam' and gator >= 7000000]

#gaji bersih
takehomepay = gator - zakat

print ('\n=======Slip Gaji Pegawai=======')
print ('\nNama Pegawai \t\t: %s'
        '\nJabatan \t\t: %s'
        '\nAgama \t\t\t: %s'
        '\nStatus Pernikahan\t: %s'
        '\nGaji Pokok \t\t: Rp %i'
        '\nTunjangan Jabatan \t: Rp %i'
        '\nTunjangan Keluarga \t: Rp %i'
        '\nBPJS \t\t\t: Rp %i'
        '\nZakat Profesi \t\t: Rp %.2f'
        '\nTake Home Pay \t\t: Rp %.2f'
        %(nama, jabatan, agama, status, gapok, tunjab, tunkel, bpjs, zakat, takehomepay))