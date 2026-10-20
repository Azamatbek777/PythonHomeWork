
# =========================================
# LOOPS VA AMALIY MASHQLAR
# =========================================

"""
1-SAVOL: continue va break farqi
--------------------------------
break  -> loopni to‘liq to‘xtatadi
continue -> faqat shu aylanishni tashlab, keyingisiga o‘tadi
"""

# Misol:
for i in range(1, 6):
    if i == 3:
        continue  # 3 chiqmaydi
    if i == 5:
        break     # 5 da loop to‘xtaydi
    print(i)

"""
2-SAVOL: for loop va while loop farqi
------------------------------------
for   -> soni oldindan ma’lum bo‘lgan takrorlashlarda
while -> shart rost bo‘lguncha davom etadi
"""

# for loop misol
for i in range(3):
    print("for:", i)

# while loop misol
i = 0
while i < 3:
    print("while:", i)
    i += 1

"""
3-SAVOL: Nested for loop (ichma-ich loop)
-----------------------------------------
Bir loop ichida yana bitta loop ishlatiladi
"""

# Nested loop misol
for i in range(1, 4):
    for j in range(1, 4):
        print(i, "*", j, "=", i * j)


# =========================================
# 1-UY VAZIFA: Uncommon elementlar
# =========================================

def uncommon_elements(list1, list2):
    result = []
    for x in list1:
        if x not in list2:
            result.append(x)
    for x in list2:
        if x not in list1:
            result.append(x)
    return result

print(uncommon_elements([1, 1, 2], [2, 3, 4]))
print(uncommon_elements([1, 2, 3], [4, 5, 6]))
print(uncommon_elements([1, 1, 2, 3, 4, 2], [1, 3, 4, 5]))


# =========================================
# 2-UY VAZIFA: n dan kichik sonlar kvadrati
# =========================================

def print_squares(n):
    for i in range(1, n):
        print(i * i)

print_squares(5)


# =========================================
# 3-UY VAZIFA: Har 3-belgidan keyin "_"
# =========================================

def insert_underscore(txt):
    vowels = "aeiouAEIOU"
    result = ""
    count = 0

    for i in range(len(txt)):
        result += txt[i]
        count += 1

        if i == len(txt) - 1:
            break

        if count == 3:
            if txt[i] in vowels or txt[i+1] == "_":
                continue
            result += "_"
            count = 0

    return result

print(insert_underscore("hello"))
print(insert_underscore("assalom"))
print(insert_underscore("abcabcdabcdeabcdefabcdefg"))


# =========================================
# 4-UY VAZIFA: Number Guessing Game
# =========================================

import random

def guessing_game():
    while True:
        secret = random.randint(1, 100)
        attempts = 10

        while attempts > 0:
            guess = int(input("1-100 oralig‘ida son kiriting: "))

            if guess > secret:
                print("Too high!")
            elif guess < secret:
                print("Too low!")
            else:
                print("You guessed it right!")
                return

            attempts -= 1
            print("Qolgan urinish:", attempts)

        retry = input("You lost. Want to play again? ")
        if retry.lower() not in ["y", "yes", "ok"]:
            break

# guessing_game()  # kerak bo‘lsa oching


# =========================================
# 5-UY VAZIFA: Password Checker
# =========================================

def password_checker():
    password = input("Parol kiriting: ")

    if len(password) < 8:
        print("Password is too short.")
        return

    has_upper = False
    for ch in password:
        if ch.isupper():
            has_upper = True
            break

    if not has_upper:
        print("Password must contain an uppercase letter.")
    else:
        print("Password is strong.")

# password_checker()  # kerak bo‘lsa oching


# =========================================
# 6-UY VAZIFA: 1 dan 100 gacha tub sonlar
# =========================================

print("Tub sonlar:")
for num in range(2, 101):
    is_prime = True
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        print(num)


# =========================================
# BONUS: Rock Paper Scissors
# =========================================

def rock_paper_scissors():
    choices = ["rock", "paper", "scissors"]
    player_score = 0
    computer_score = 0

    while player_score < 5 and computer_score < 5:
        player = input("rock/paper/scissors: ").lower()
        computer = random.choice(choices)

        print("Computer:", computer)

        if player == computer:
            print("Draw!")
        elif (player == "rock" and computer == "scissors") or \
             (player == "paper" and computer == "rock") or \
             (player == "scissors" and computer == "paper"):
            print("You win!")
            player_score += 1
        else:
            print("Computer wins!")
            computer_score += 1

        print("Score:", player_score, "-", computer_score)

    if player_score == 5:
        print("🎉 You won the match!")
    else:
        print("😢 Computer won the match!")

# rock_paper_scissors()  # kerak bo‘lsa oching
