class beratIdeal:
    tinggi = 0
    berat = 0
    
    def __init__(self, tinggi, berat):
        self.tinggi = tinggi
        self.berat = berat

    def perhitungan(self):
        bmi =self.berat / (self.tinggi * self.tinggi)
        if bmi < 18.5:
            ket = "kurus"
        elif bmi >= 18.5 and bmi <= 24.9:
            ket = 'ideal'
        elif bmi >= 18.5 and bmi <= 29.9:
            ket = 'Gemuk'
        else:
            ket = 'Obesitas'

        print(f"Hasil perhitungan BMI Dengan\nBerat\t\t: {self.berat} \nTinggi\t\t: {self.tinggi} Cm \nKeterengan\t: {ket}")
