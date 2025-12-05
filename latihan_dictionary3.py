#1 buat dic
menu = {"ayam bakar": 20,
        "sate ayam": 25,
        "batagor": 10,
        "teh pucuk": 5
        }

#2 simpan data ke list/variable baru
cart=[]
total = 0

#3tampilan daftar menu
print("------ DAFTAR MENU--------")
for key, value in menu.items():
    print(f"{key:10} : {value:}k")
print("------ DAFTAR MENU--------")

#4 memilih menu
while True:
    pesanan = input("pilih makanan (q untuk keluar):").lower()
    
    if pesanan == "q":
        break
    elif menu.get(pesanan) is not None:
            cart.append(pesanan)
            
#5 loop pesanan dan total
print("------PESANAN--------")
for pesanan in cart:
    total = menu.get(pesanan)
    print(pesanan)
print()
print(f"Total : {total}K")
print("------PESANAN--------")
