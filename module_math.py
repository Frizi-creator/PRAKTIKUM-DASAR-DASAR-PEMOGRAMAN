import math
from urllib.request import urlopen


print("====SIMULASI PERGERAKAN / JARAK TEMPUH====")

#KOORDINAT TITIK AWAL
x1 = float(input("posisi awal x : "))
y1 = float(input("posisi awal y : "))

#KOORDINAT TITIK AKHIR
x2 = float(input("posisi awal x : "))
y2 = float(input("posisi awal y : "))

#FUNGSI MENGHITUNG JARANG TEMPUH
jarak = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

#PRINT HASIL
print('\nJarak tempuh Anda :', round(jarak,2), 'Meter')

#python bisa mabil data dari web = pake python