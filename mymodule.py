# mymodule.py

import math

def tambah(bil1, bil2):
    hasil = bil1 + bil2
    print('hasil tambah dari %i + %i = %i' % (bil1, bil2, hasil))

def kurang(bil1, bil2):
    hasil = bil1 - bil2
    print('hasil pengurangan dari %i - %i = %i' % (bil1, bil2, hasil))

def kali(bil1, bil2):
    hasil = bil1 * bil2
    print('hasil perkalian dari %i * %i = %i' % (bil1, bil2, hasil))

def pangkat(bil1, bil2):
    # math.pow returns a float
    hasil = math.pow(bil1, bil2) 
    print('hasil pemangkatan dari %i ^ %i = %.2f' % (bil1, bil2, hasil))