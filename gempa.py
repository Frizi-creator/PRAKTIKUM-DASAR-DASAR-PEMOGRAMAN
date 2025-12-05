class Gempa:
    #member 1 variabel
    lokasi = ''
    skala = 0

    #member 2 Kosntruktor
    def __init__(self,lokasi,skala):
        self.lokasi = lokasi
        self.skala = skala

    #member 3 Methode
    def dampak(self):
        if( self.skala < 2):
            ket = 'tidak terasa'
        elif(self.skala >= 2 and self.skala <4):
            ket = 'Pada Bangunan, retak - retak'
        elif(self.skala >= 4 and self.skala <6):
            ket ='bangunan pada roboh'
        else:
            ket ='berpotensi tsunami'
        print(f"telah terjadi gempa di {self.lokasi} dengan skala {self.skala} Ritcher. Akan Berdampak {ket}")