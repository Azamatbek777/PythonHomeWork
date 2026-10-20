# ===============================
# RO‘YXAT (LIST) MISOLLARI
# ===============================

royxat = [1, 2, 3, 2, 4, 2, 5]
son = 2

# 1. Element necha marta qatnashganini topish
print("Necha marta qatnashgan:", royxat.count(son))

# 2. Elementlar yig‘indisi
print("Yig‘indi:", sum(royxat))

# 3. Eng katta element
print("Eng katta:", max(royxat))

# 4. Eng kichik element
print("Eng kichik:", min(royxat))

# 5. Element bor-yo‘qligini tekshirish
print("Element bormi:", son in royxat)

# 6. Birinchi element
print("Birinchi element:", royxat[0] if royxat else None)

# 7. Oxirgi element
print("Oxirgi element:", royxat[-1] if royxat else None)

# 8. Birinchi 3 ta element
print("Birinchi 3 ta:", royxat[:3])

# 9. Teskari ro‘yxat
print("Teskari:", royxat[::-1])

# 10. Saralangan ro‘yxat
print("Saralangan:", sorted(royxat))

# 11. Takrorlanmagan elementlar
print("Takrorlanmas:", list(dict.fromkeys(royxat)))

# 12. Element qo‘shish
royxat.insert(1, 99)
print("Qo‘shilgandan keyin:", royxat)

# 13. Element indeksi
print("Index:", royxat.index(2))

# 14. Bo‘shligini tekshirish
print("Bo‘shmi:", len(royxat) == 0)

# 15. Juft sonlar soni
juft = 0
for i in royxat:
    if i % 2 == 0:
        juft += 1
print("Juftlar soni:", juft)

# 16. Toq sonlar soni
toq = 0
for i in royxat:
    if i % 2 != 0:
        toq += 1
print("Toqlar soni:", toq)

# 17. Ikki ro‘yxatni qo‘shish
royxat2 = [10, 20]
print("Birlashtirilgan:", royxat + royxat2)

# 18. Elementni almashtirish
if 2 in royxat:
    royxat[royxat.index(2)] = 100
print("Almashtirilgan:", royxat)

# 19. Ikkinchi eng katta
print("2-eng katta:", sorted(set(royxat))[-2])

# 20. Ikkinchi eng kichik
print("2-eng kichik:", sorted(set(royxat))[1])

# 21. Faqat juftlar
juftlar = []
for i in royxat:
    if i % 2 == 0:
        juftlar.append(i)
print("Juftlar:", juftlar)

# 22. Faqat toqlar
toqlar = []
for i in royxat:
    if i % 2 != 0:
        toqlar.append(i)
print("Toqlar:", toqlar)

# 23. Uzunlik
print("Uzunlik:", len(royxat))

# 24. Nusxa olish
nusxa = royxat[:]
print("Nusxa:", nusxa)

# 25. O‘rtadagi element(lar)
n = len(royxat)
if n % 2 == 1:
    print("O‘rta:", royxat[n // 2])
else:
    print("O‘rtadagilar:", royxat[n//2 - 1], royxat[n//2])

# 26. Saralanganligini tekshirish
print("Saralanganmi:", royxat == sorted(royxat))

# 27. Elementlarni takrorlash
takror = []
for i in royxat:
    takror.extend([i, i])
print("Takrorlangan:", takror)

# 28. O‘ngga aylantirish
k = 2
print("Aylantirilgan:", royxat[-k:] + royxat[:-k])

# 29. Oraliq ro‘yxat
print("1 dan 10 gacha:", list(range(1, 11)))

# 30. Musbatlar yig‘indisi
musbat = 0
for i in royxat:
    if i > 0:
        musbat += i
print("Musbat yig‘indi:", musbat)

# 31. Manfiylar yig‘indisi
manfiy = 0
for i in royxat:
    if i < 0:
        manfiy += i
print("Manfiy yig‘indi:", manfiy)

# 32. Palindrom tekshirish
print("Palindrommi:", royxat == royxat[::-1])

# 33. Ichma-ich ro‘yxat
ichma_ich = []
qadam = 3
for i in range(0, len(royxat), qadam):
    ichma_ich.append(royxat[i:i+qadam])
print("Ichma-ich:", ichma_ich)


# ===============================
# KORTEJ (TUPLE)
# ===============================

kortaj = (1, 2, 3, 2, 4)

print("Necha marta:", kortaj.count(2))
print("Eng katta:", max(kortaj))
print("Eng kichik:", min(kortaj))
print("Element bormi:", 2 in kortaj)
print("Birinchi:", kortaj[0])
print("Oxirgi:", kortaj[-1])
print("Uzunlik:", len(kortaj))
print("Birinchi 3 ta:", kortaj[:3])
print("Qo‘shilgan:", kortaj + (5, 6))
print("Bo‘shmi:", len(kortaj) == 0)
print("2-eng katta:", sorted(set(kortaj))[-2])
print("2-eng kichik:", sorted(set(kortaj))[1])
print("Bitta elementli:", (9,))
print("Ro‘yxatdan kortej:", tuple(royxat))
print("Teskari:", kortaj[::-1])
print("Palindrommi:", kortaj == kortaj[::-1])
print("Takrorlanmas:", tuple(dict.fromkeys(kortaj)))


# ===============================
# TO‘PLAM (SET)
# ===============================

toplam1 = {1, 2, 3, 4}
toplam2 = {3, 4, 5}

print("Birlashma:", toplam1 | toplam2)
print("Kesishma:", toplam1 & toplam2)
print("Ayirma:", toplam1 - toplam2)
print("Qism to‘plammi:", toplam1.issubset(toplam2))
print("Element bormi:", 3 in toplam1)
print("Uzunlik:", len(toplam1))
print("Ro‘yxatdan to‘plam:", set(royxat))
toplam1.discard(2)
print("O‘chirilgan:", toplam1)
toplam1.clear()
print("Tozalangan:", toplam1)
print("Bo‘shmi:", len(toplam1) == 0)
print("Juftlar:", {i for i in toplam2 if i % 2 == 0})
print("Toqlar:", {i for i in toplam2 if i % 2 != 0})
print("1-10 to‘plam:", set(range(1, 11)))


# ===============================
# LUG‘AT (DICTIONARY)
# ===============================

lugat = {"a": 1, "b": 2, "c": 1}

print("Qiymat:", lugat.get("a"))
print("Kalit bormi:", "a" in lugat)
print("Kalitlar soni:", len(lugat))
print("Kalitlar:", list(lugat.keys()))
print("Qiymatlar:", list(lugat.values()))

lugat2 = {"d": 4}
print("Birlashtirilgan:", lugat | lugat2)

lugat.pop("b", None)
print("O‘chirilgan:", lugat)

print("Bo‘shmi:", len(lugat) == 0)

lugat["a"] = 10
print("Yangilangan:", lugat)

teskari = {}
for k, v in lugat.items():
    teskari[v] = k
print("Teskari lug‘at:", teskari)

kalitlar = []
for k, v in lugat.items():
    if v == 1:
        kalitlar.append(k)
print("Qiymatga mos kalitlar:", kalitlar)

print("Ro‘yxatdan lug‘at:", dict(zip(["x", "y"], [9, 8])))

ichma_ich_lugat = {"a": {"x": 1}}
bor = False
for v in ichma_ich_lugat.values():
    if isinstance(v, dict):
        bor = True
print("Ichma-ich bormi:", bor)

print("Unikal qiymatlar soni:", len(set(lugat.values())))
print("Kalit bo‘yicha saralash:", dict(sorted(lugat.items())))
print("Birinchi juftlik:", next(iter(lugat.items())))
