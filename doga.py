"""Szimuláljuk egy 20 oldalú D&D kocka 100 db dobását! A dobásokat egy listában tároljuk! Majd oldjuk meg a következő feladatokat!
Minden feladat előtt a program írja ki a feladat sorszámát!

1. Volt-e 6-os a dobások között?
2. Hányadikra sikerült először 18-nál nagyobbat dobni?
3. Hány darab 1-est dobtak?
4. Melyik volt a legnagyobb dobás a 10-nél kisebbek közül, és hányadik dobás volt?
5. Mennyi a 4-es dobások szorzata?"""

#random belett importalva
import random

#lista létrehozva
dobasok = []

#100 dobás generálás
for i in range(1, 101):
    dobasok.append(random.randint(1, 20))
print(f" itt vannak a dobások: {dobasok}")

#első feladat iffel
print("1. Volt-e 6-os a dobások között?")
if dobasok.count(6) > 0:
    print("Volt")
else:
    print("Nem volt")

#második feladat forral és iffel
print("2. Hányadikra sikerült először 18-nál nagyobbat dobni?")
nagyobb_mint_tizennyolc = 1
for i in dobasok:
    if i > 18:
        nagyobb_mint_tizennyolc = i
if nagyobb_mint_tizennyolc == 1:
    print("Nincs 18-nál nagyobb dobás")
else:
    tizennyolc_dobas = dobasok.index(nagyobb_mint_tizennyolc) + 1
    print(f"{tizennyolc_dobas}. dobásra jött ki")


#harmadik feladat counttal
print("3. Hány darab 1-est dobtak?")
num_of_one = dobasok.count(1)
print(f"ennyi darabb egyes volt: {num_of_one}")


#negyedik feladat iffel és indexszel
print("4. Melyik volt a legnagyobb dobás a 10-nél kisebbek közül, és hányadik dobás volt?")
legnagyobb_dobas = 1
for i in dobasok:
    if i < 10 and i > legnagyobb_dobas:
        legnagyobb_dobas = i
dobas_szama = dobasok.index(legnagyobb_dobas) + 1
print(f"A 10-nél kisebb legnagyobb dobás: {legnagyobb_dobas} és a(z) {dobas_szama}. dobásra dobtuk ki")


#ötödik feladat
print("5. Mennyi a 4-es dobások szorzata?")
num_of_four = dobasok.count(4)
if num_of_four > 0:
    print( 4 ** num_of_four)
else:
    print("Nincs 4es a dobások között")
