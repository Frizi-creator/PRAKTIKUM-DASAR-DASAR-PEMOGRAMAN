import math

class Lingkaran:
    #Atribut
    jari2 = 0
    diameter = 0
    phi = 3.14
    luas = 0
    keliling = 0
    
    #Method Konstruktor
    def _init_(self, jari2):
        self.jari2 = jari2
        self.diameter = 2 * jari2
    
    #Method 2 Menghitung luas dan keliling
    def hitung(self):
        self.luas = self.phi * (self.jari2 ** 2)
        self.keliling = self.phi * self.diameter
        print(f"Luas Lingkaran dengan jari-jari {self.jari2} cm adalah {self.luas} cm^2")
        print(f"Keliling Lingkaran dengan jari-jari {self.jari2} cm adalah {self.keliling} cm")