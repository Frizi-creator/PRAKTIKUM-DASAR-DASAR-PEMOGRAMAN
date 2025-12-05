#list
data = (1,2,3,4)

#sekumpulan data numbers
data_numbers = [1,2,3,4]

#sekuumpulan data string
data_string = ["ucup", "asep", "udin"]
print(data_string)

#sekumpulan data boolean
data_boolean = [True, False, True, False]
print (data_boolean)

#sekumpulan data campuran
data_campuran= [1,"ucup",2, "asep",3, True,False]

#list multidimensi
list_makanan = [
    ["Bakwan", "Combro", "misro"],
    ["Sop Iga", "Sop Buntut", "Sop Kaki"],
    ["Nasi Goreng", "Nasi Uduk", "Nasi Ramas"]
]
print('---cetak per item---')
print (list_makanan[0][0])
print (list_makanan[0][1])
print (list_makanan[2][2])

print ("====cetak sesuai neste loop====")
for menu in list_makanan:
    for makanan in menu:
        print(menu)
        
#manipulasi list
data = ["ucup", "ujang", "jul", "ucok"]

#mengambil data dari lit ini
data_0 = data[-1]
print(data_0)
data_0 = data[1]
print(data_0)

#mengambil info panjang list
jumlah_data = len(data)
print(jumlah_data)

#manipulasi
#Menambahkan item ke dalam list
print
("\n data sebelum ditambahkan = \n")
print("\n data setelah ditambahkan =\n", data)

#data sesuai posisi list
data.insert(1,"Freeze")
print("\n data setelah ditambahkan =\n", data)

#menambah diakhir
data.append("Freeze")
print("\n data setelah ditambahkan =\n", data)

#menambahkan list dengan list
data_baru = ['Faris', 'jhony', 'apoy']
data.extend(data_baru)
print('\nkelompok gabungan =\n', data)

#Merubah Item List
data[3] = "jokowi"
print ('Data Yang Sudah Dirubah', data)

#Menghapus item 
data.remove('ujang')
print('Data terhapus :\n', data)

#menghapus item list dari Urutan Paling Belakang
data.pop()
print('data akhir :\n', data)

