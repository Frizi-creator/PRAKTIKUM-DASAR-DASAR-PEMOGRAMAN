baris = 1
while baris <=5:
    print('@' * baris)
    baris += 1

baris = 5
while baris >=1:
    print('*' * baris)
    baris -= 1

a = 5
s = a - 1 # for spaces
for i in range(0, a):
    for j in range(0, s):
        print(' ', end='')
    s -= 1
    for j in range(0, i + 1):
        print('* ', end='')
    print('')