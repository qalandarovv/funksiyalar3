##1-masala
# ism = input("Ismingizni kiriting: ")
# print(f"Assalomu alaykum, {ism}!")

##2-masala
# a = float(input("Birinchi sonni kiriting: "))
# b = float(input("Ikkinchi sonni kiriting: "))
#
# if a > b:
#     print(a)
# else:
#     print(b)


##3-masala
# matn = input("Matn kiriting: ")
# print(matn[::-1])

##4-masala
# royxat = eval(input("Ro'yxatni kiriting: "))
# print(sum(royxat))


##5-masala
# matn = input("Matn kiriting: ")
# print(matn.title())

##6-masala
# son = int(input("Son kiriting: "))
#
# tub = True
# if son < 2:
#     tub = False
# else:
#     for i in range(2, son):
#         if son % i == 0:
#             tub = False
#             break
#
# print(tub)


##7-masala
# matn = input("Matn kiriting: ")
# hisob = {}
#
# for harf in matn:
#     if harf in hisob:
#         hisob[harf] += 1
#     else:
#         hisob[harf] = 1
#
# print(hisob)

##8-masala
# matn = input("Matn kiriting: ")
# matn_kichik = matn.lower()
#
# print(matn_kichik == matn_kichik[::-1])

##9-masala
# royxat = eval(input("Ro'yxatni kiriting: "))
# kvadratlar = [x**2 for x in royxat]
# print(kvadratlar)


##10-masala
# royxat = eval(input("Ro'yxatni kiriting: "))
# musbat_sonlar = [x for x in royxat if x > 0]
# print(musbat_sonlar)

##11-masala
# son = int(input("Son kiriting: "))
#
# faktorial = 1
# for i in range(1, son + 1):
#     faktorial *= i
#
# print(faktorial)


##12-masala
# dict1 = eval(input("Birinchi dictionary ni kiriting: "))
# dict2 = eval(input("Ikkinchi dictionary ni kiriting: "))
#
# birlashtirilgan = dict1.copy()
# birlashtirilgan.update(dict2)
#
# print(birlashtirilgan)

##13-masala
# n = int(input("Nechta Fibonacci soni kerak? "))
# fibo = []
# a, b = 0, 1
# for _ in range(n):
#     fibo.append(a)
#     a, b = b, a + b

# print(fibo)

##14-masala
# nested = eval(input("Ichma-ich ro'yxatni kiriting: "))
# flat = []
#
# for sublist in nested:
#     for item in sublist:
#         flat.append(item)
#
# print(flat)

##15-masala
# soz1 = input("Birinchi so'zni kiriting: ").replace(" ", "").lower()
# soz2 = input("Ikkinchi so'zni kiriting: ").replace(" ", "").lower()
#
# print(sorted(soz1) == sorted(soz2))

##16-masala
# royxat = eval(input("Ro'yxatni kiriting: "))
# yangi_royxat = []
# for item in royxat:
#     if item not in yangi_royxat:
#         yangi_royxat.append(item)
#
# print(yangi_royxat)

##17-masala
# royxat = eval(input("Ro'yxatni kiriting: "))
#
# eng_kop = royxat[0]
# max_soni = royxat.count(eng_kop)
#
# for item in royxat:
#     if royxat.count(item) > max_soni:
#         eng_kop = item
#         max_soni = royxat.count(item)
#
# print(eng_kop)

##18-masala
# ism = eval(input("Ismlar ro'yxatini kiriting: "))
# yosh = eval(input("Yoshlar ro'yxatini kiriting: "))
#
# natija = list(zip(ism, yosh))
# print(natija)

##19-masala
# def fibonacci():
#     a, b = 0, 1
#     while True:
#         yield a
#         a, b = b, a + b
#
# n = int(input("Nechta Fibonacci sonini ko'rsataylik? "))
#
# count = 0
# for num in fibonacci():
#     print(num, end=' ')
#     count += 1
#     if count >= n:
#         break

##20-masala
# def fibonacci_generator(n):
#     a, b = 0, 1
#     for _ in range(n):
#         yield a
#         a, b = b, a + b
#
# n = 15
# for num in fibonacci_generator(n):
#     print(num, end=' ')

##22-masala
# memo = {}
# def fibonacci(n):
#     if n in memo:
#         return memo[n]
#     if n <= 1:
#         memo[n] = n
#     else:
#         memo[n] = fibonacci(n-1) + fibonacci(n-2)
#     return memo[n]
#
# print(fibonacci(50))
# print(fibonacci(100))

# ##23-masala
# def binary_search(arr, target):
#     left, right = 0, len(arr) - 1
#     while left <= right:
#         mid = (left + right) // 2
#         if arr[mid] == target:
#             return mid
#         elif arr[mid] < target:
#             left = mid + 1
#         else:
#             right = mid - 1
#     return -1
#
# arr = [1, 3, 5, 7, 9, 11, 13]

##24-masala
# import json
#
# # JSON matn ko'rinishida
# json_data = '''
# [
#     {"ism": "Ali", "yosh": 20, "ball": 85},
#     {"ism": "Vali", "yosh": 19, "ball": 92}
# ]
# '''
# data = json.loads(json_data)
#
# print(data)


##25-masala
# class Talaba:
#     def __init__(s, ism, yosh, ballar): s.ism, s.yosh, s.ballar = ism, yosh, ballar
#     def o(s): return sum(s.ballar)/len(s.ballar)
#
# talabalar = [Talaba("Ali",20,[90,85,88]), Talaba("Vali",19,[92,92,92]), Talaba("Hasan",21,[80,80,80])]
#
# print("Barcha talabalar:")
# for t in talabalar:
#     print(f"{t.ism} ({t.yosh} yosh) - O'rtacha: {t.o():.2f}")
#
# eng_yaxshi = max(talabalar, key=lambda x: x.o())
# print("\nEng yaxshi talaba:")
# print(f"{eng_yaxshi.ism} ({eng_yaxshi.yosh} yosh) - O'rtacha: {eng_yaxshi.o():.2f}")

