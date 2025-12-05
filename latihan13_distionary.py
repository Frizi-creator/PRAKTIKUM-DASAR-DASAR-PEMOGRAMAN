#nested distionary data nilai siswa
capitals = {"USA" : "Washington D.C",
            "India" : "New Delhi",
            "Japan" : "Tokyo",
            "Palestine" : "Gaza",}

#print(capitals)
print(capitals.get("USA"))
print(capitals.get("India"))

#capitalsupdate
capitals.update({"USA": "Los Angels"})
capitals.update({"Indonesia" : "Depok"})
#versisimpel
capitals["India"]= "Mumbai"
print(capitals) 

#delete item
del capitals["Japan"] 
capitals.popitem()   
print(capitals)   






