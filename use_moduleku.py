import mymodule
import mymodule as hitung
from mymodule import tambah, kali, kurang, pangkat
from mymodule import tambah as t, pangkat as p, kali as k, kurang as r

print('-----cara1 penggunaan modul------')
mymodule.tambah(3, 2)
# FIX: Added arguments (3, 2)
mymodule.kurang(3, 2) 
mymodule.pangkat(2, 3)


print('\n-----cara2 penggunaan modul dengan alias------')
hitung.tambah(3, 2)
# FIX: Added arguments (3, 2)
hitung.kurang(3, 2)
hitung.pangkat(2, 3)


print('\n-----cara3 penggunaan panggil sebagian fungsi------')
tambah(3, 2)
pangkat(2, 3)


print('\n-----cara4 penggunaan modul dengan memanggil semua fungsi------')
tambah(3, 2)
kurang(2, 3)
pangkat(2, 3)
kali(2, 3)


print('\n-----cara5 penggunaan moodul dengan cara panggil alias fungsi------')
t(3, 2)
r(2, 3)
p(2, 3)
k(2, 3)