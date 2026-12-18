from Geometri import dikUcgen, daire

kısaKenar1 = float(input("1. kenar: "))
kısaKenar2 = float(input("2. kenar: "))
hipotenüs = float(input("Hipotenüs: "))
yarıçap = float(input("Yarıçap: "))

print("Dik üçgenin çevresi:", dikUcgen.çevreBul(kısaKenar1, kısaKenar2, hipotenüs))
print("Dik üçgenin alanı:", dikUcgen.alanBul(kısaKenar1, kısaKenar2))
print("Dairenin çevresi:", daire.çevreBul(yarıçap))
print("Dairenin alanı:", daire.alanBul(yarıçap))
