'''
import sqlite3

# 1️⃣ Ma'lumotlar bazasini yaratish va jadval
conn = sqlite3.connect("roster.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Roster (
    Ism TEXT,
    Turlar TEXT,
    Yosh INTEGER
)
""")

# 2️⃣ Ma'lumotlarni kiritish
characters = [
    ("Benjamin Sisko", "Inson", 40),
    ("Jadzia Dax", "Trill", 300),
    ("Kira Nerys", "Bajoran", 29)
]

cursor.executemany("INSERT INTO Roster (Ism, Turlar, Yosh) VALUES (?, ?, ?)", characters)
conn.commit()

# 3️⃣ Ma'lumotlarni yangilash
cursor.execute("UPDATE Roster SET Ism = ? WHERE Ism = ?", ("Ezri Dax", "Jadzia Dax"))
conn.commit()

# 4️⃣ So'rov ma'lumotlari
print("🌟 Bajoran turlaridagi qahramonlar:")
cursor.execute("SELECT Ism, Yosh FROM Roster WHERE Turlar = ?", ("Bajoran",))
for row in cursor.fetchall():
    print(row)

# 5️⃣ 100 yildan oshganlarni o'chirish
cursor.execute("DELETE FROM Roster WHERE Yosh > ?", (100,))
conn.commit()

# 6️⃣ Bonus: Rank ustuni qo'shish va ma'lumotlarni yangilash
cursor.execute("ALTER TABLE Roster ADD COLUMN Rank TEXT")
conn.commit()

ranks = [
    ("Benjamin Sisko", "Kapitan"),
    ("Ezri Dax", "Leytenant"),
    ("Kira Nerys", "Asosiy")
]

for name, rank in ranks:
    cursor.execute("UPDATE Roster SET Rank = ? WHERE Ism = ?", (rank, name))
conn.commit()

# 7️⃣ Oldindan so'rov (Yosh bo'yicha kamayish tartibi)
print("\n🌟 Barcha qahramonlar (Yosh bo'yicha kamayish tartibida):")
cursor.execute("SELECT Ism, Turlar, Yosh, Rank FROM Roster ORDER BY Yosh DESC")
for row in cursor.fetchall():
    print(row)
'''
import sqlite3

# 1️⃣ Ma'lumotlar bazasini yaratish va jadval
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Books (
    Sarlavha TEXT,
    Muallif TEXT,
    Year_Published INTEGER,
    Janr TEXT
)
""")

# 2️⃣ Ma'lumotlarni kiritish
books = [
    ("Mockingbirdni o'ldirish", "Harper Li", 1960, "Badiiy asarlar"),
    ("1984", "Jorj Orvell", 1949, "Distopik"),
    ("Buyuk Getsbi", "F. Skott Fitsjerald", 1925, "Klassik")
]

cursor.executemany("INSERT INTO Books (Sarlavha, Muallif, Year_Published, Janr) VALUES (?, ?, ?, ?)", books)
conn.commit()

# 3️⃣ Ma'lumotlarni yangilash
cursor.execute("UPDATE Books SET Year_Published = ? WHERE Sarlavha = ?", (1950, "1984"))
conn.commit()

# 4️⃣ So'rov ma'lumotlari
print("\n🌟 Distopik janridagi kitoblar:")
cursor.execute("SELECT Sarlavha, Muallif FROM Books WHERE Janr = ?", ("Distopik",))
for row in cursor.fetchall():
    print(row)

# 5️⃣ 1950-yilgacha chop etilganlarni o'chirish
cursor.execute("DELETE FROM Books WHERE Year_Published <= ?", (1950,))
conn.commit()

# 6️⃣ Bonus: Rating ustuni qo'shish va yangilash
cursor.execute("ALTER TABLE Books ADD COLUMN Rating REAL")
conn.commit()

ratings = [
    ("Mockingbirdni o'ldirish", 4.8),
    ("1984", 4.7),
    ("Buyuk Getsbi", 4.5)
]

for title, rating in ratings:
    cursor.execute("UPDATE Books SET Rating = ? WHERE Sarlavha = ?", (rating, title))
conn.commit()

# 7️⃣ Oldindan so'rov (Year_Published bo'yicha o'sish tartibi)
print("\n🌟 Barcha kitoblar (Yil bo'yicha o'sish tartibida):")
cursor.execute("SELECT Sarlavha, Muallif, Year_Published, Janr, Rating FROM Books ORDER BY Year_Published ASC")
for row in cursor.fetchall():
    print(row)

conn.close()

conn.close()
