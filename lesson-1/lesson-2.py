### Raqam ma'lumotlari turidagi savollar:
#1-masala
"""
print(round(float(input("son yozing")),2)) #yoki
r=float(input())
print(f"{r:.2f}")
"""
#2-masala
"""
a=float(input("Birinchi sonni kiriting"))
b=float(input("Ikkinchi sonni kiriting"))
c=float(input("Uchinchi sonni kiriting"))
"""
#ikki xil kiritish usuli
"""
a,b,c=map(float,input().split(" "))
"""
"""
print(max(a,b,c))
print(min(a,b,c))
"""

#3-masala
"""
Km=float(input("Kilometrni kiriting"))
metr=Km*1000
santimetr=metr*100
print("Metr: ",metr)
print("Santimetr: ",santimetr)
"""

#4-masala
"""
x=int(input())
y=int(input())
print(x//y)
print(x%y)
"""

#5-masala
"""
selsiy=float(input("Selsiyni kiriting"))
Farengeyt=(selsiy*9/5)+32
print(Farengeyt)
"""

#6-masala
"""
print(abs(int(input("raqam kiriting")))%10)
"""

#7-masala
"""
s=int(input())
if s%2==0:
    print("juft")
else:
    print("toq")
"""
#Sring Savollar
#1-masala
'''
ism=str(input("Ismingiz nima?"))
tugilgan_yil=int(input("Nechanchi yilda tug'ilgansiz?"))
print(ism,"Siz",(2026-(tugilgan_yil)),"yoshda siz")
'''
#2-masala
'''
txt = "LMaasleitbtui"
print(txt[1] + txt[3] + txt[5] + txt[7] + txt[9])
print(txt[2] + txt[4] + txt[6] + txt[8] + txt[10])
'''
#3-masala
'''
d=str(input())
print(len(d))
print(d.upper())
print(d.lower())
print(d.title())
print(d.capitalize())
'''
#4-masala
'''
f=str(input())
if f==f[::-1]:
    print("Palindrome")
else:
    print("No Palindrome")
'''
#5-masala
'''
g=str(input())
h="aeuio"
u=0
ud=0
for j in g:
    print(j)
    if j in h:
        u=u+1
    else:
        ud=ud+1
print(u,ud)
'''

#6-masala
'''
k,l=map(str,input().split())
if l in k :
    print("ichiga oladi")
else:
    print("ichiga olmaydi")
'''
#7-masala
'''
soz = input()
eski = input()
yangi = input()
print(soz.replace(eski, yangi))
'''

# 8-masala
'''
text = input()
print(text[0])
print(text[-1])
'''

# 9-masala
'''
text = input()
print(text[::-1])
'''

# 10-masala
'''
sentence = input()
print(len(sentence.split()))
'''

# 11-masala
'''
text = input()
has_digit = False
for ch in text:
    if ch.isdigit():
        has_digit = True
print(has_digit)
'''

# 12-masala
'''
words = input().split()
sep = input()
print(sep.join(words))
'''

# 13-masala
'''
text = input()
print(text.replace(" ", ""))
'''

# 14-masala
'''
a = input()
b = input()
print(a == b)
'''

# 15-masala
'''
sentence = input()
words = sentence.split()
result = ""
for w in words:
    result += w[0].upper()
print(result)
'''

# 16-masala
'''
text = input()
ch = input()
print(text.replace(ch, ""))
'''
# 17-masala
'''
text = input()
result = ""
for ch in text:
    if ch.lower() in "aeiou":
        result += "*"
    else:
        result += ch
print(result)
'''
# 18-masala
'''
text = input()
start = input()
end = input()
print(text.startswith(start))
print(text.endswith(end))
'''

#BOOLEAN (MANTIQIY) SAVOLLAR


#1-masala
'''
username = input()
password = input()
print(bool(username) and bool(password))
'''
# 2-masala
'''
a = float(input())
b = float(input())
print(a == b)
'''
# 3-masala
'''
n = int(input())
print(n > 0 and n % 2 == 0)
'''
# 4-masala
'''
a = input()
b = input()
c = input()
print(a != b and a != c and b != c)
'''
# 5-masala
'''
a = input()
b = input()
print(len(a) == len(b))
'''
# 6-masala
'''
n = int(input())
print(n % 3 == 0 and n % 5 == 0)
'''
# 7-masala
'''
a = int(input())
b = int(input())
print(a + b > 50)
'''
# 8-masala
'''
n = int(input())
print(10 <= n <= 20)
'''





