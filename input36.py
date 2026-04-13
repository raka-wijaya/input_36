print("=====================\nsalendra rakha wijaya\n241080200064\n=====================")
#angka
angka = 36

#pyhton method
def faktor_angka(angka):
    faktor = []
    for i in range(1, angka + 1):
        if angka % i == 0:
            faktor.append(i)
    return faktor

#faktor dari angka
faktor_list = faktor_angka(angka)

#hasil dari faktor
print(f"faktor dari {angka} adalah : {faktor_list}")

