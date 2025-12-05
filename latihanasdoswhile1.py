print("....Cetak no 10 - 15....")
no = 10
while(no <= 15):
    print("no ",no)
    no += 1


print("....Cetak no 10 - 15....")
no = 10
while(no <= 15):
    print("no ",no)
    no += 1


no = 10
while(no >= 1):
    #if(no % 2 == 0)
    #if(no % 2 == 1)
    print("no ",no)
    no -= 1

print("....Cetak no 10 - 15....")
no = 10
while(no >= 15):
    print("no ",no)
    no = 1

#print segitiga siku
for baris in range(5):
    for bintang in range(baris+1):
        
        print("*", end='')
    print('')

#print segitiga siku terbalik
sp = 6
for bar in range (0, sp):
        for bin in range (0, sp-1):
            print('*', end='')
        sp -= 1
        print('')


