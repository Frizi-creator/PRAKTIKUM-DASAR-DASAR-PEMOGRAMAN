buah2an = ['Pepaya', 'Mangga', 'Pisang', 'apel', 'jambu', 'strawberry']

#gantibuah
print("Buah index 2:" ,buah2an[2])
buah2an [2] = 'pisang'
print("Buah index 2:" ,buah2an[2])
print("Buah index 4:" ,buah2an[4])
del buah2an [4]

#cetak semua elemen
print ('---cetaksemua----')
buah2an.insert(3, 'naga')
buah2an.append('jeruk')

for buah in buah2an:
    print('buah', buah)
    
#potong elemen 1 dan 3
print('buah', buah2an [1:5])