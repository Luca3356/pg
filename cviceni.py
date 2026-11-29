# def conversion(value):
#     try:
#         value = int(value)
#     except ValueError:
#         value = 0
#     return value

# def division(a, b):
#     a = conversion(a)
#     b = conversion(b)
#     return a / b



# if __name__ == "__main__":

#     try:

#     data = ["10", "5", "A", "0", "3"]
#     numbers = []

#     for value in data:
#         try:
    
#             number = int(value) + 1
#         except ValueError:
#             print(f"nelze zkonvertovat textovou hodnotu ´ {value}´ na cislo")
#             continue
#     numbers.append(number)

#     print(numbers)

# import os
# import sys 

# if __name__ == "__main__":

#     filename = input("zadej jmoeno souboru: ")

#     if not os.path.exists(filename):
#         print("soubor neexistuje")
#         sys.exit()
#     fp = open(filename, r)    
#     content = fp.read()
#     print(content)
#     fp.close()    

# if __name__ == "__main__":

#         try:
#             filename = input("zadej jmeno souboru: ")
#             fp = open(filename, "r")
#             try:
                 
#                 content = fp.read()
#                 print(content)
#             except Exception:
#                     print("soubor nelze otevřít")
#         except FileNotFoundError:
#             print("soubor neexistuje")
#         except Exception as e:
#             print(type(e))
#         finally:
#              fp.close()

# if __name__ == "__main__":

#     while True:
#         filename = input("zadej jmeno souboru: ")
#         try:
#             fp = open(filename, "r")
#             content = fp.read()
#             print(content)
#             fp.close()
#             break
#         except FileNotFoundError:
#             print("soubor neexistuje")

# if __name__ == "__main__":

#     while True:
#         filename = input("zadej jmeno souboru: ")
#         text = input("zadej text: ")
#         try:
#             with open(filename, "w") as fp:
#                 fp.write(text)
#             break
#         except FileNotFoundError:
#             print("soubor neexistuje")

# import sys
# import csv

# if __name__ == "__main__":

#         if len(sys.argv) <= 1:
#              print(f"Usage: {sys.argv[0]} file_name") 
#              sys.exit(1)  

#         filename = sys.argv[1]
#         base, ext =  filename.split('.')
#         newfile = f"{base}2.{ext}"

#         with open(newfile, "w") as fw:
#               writer = csv.writer(fw)
#               with open(filename, "r") as f:
#                 reader = csv.rader(f)
#                 for line in reader:
#                     price = float(line[2])
#                     price *= 1.1
#                     line[2] = round(price, 2)
#                     writer.writerow(line)

# import math
# print(math.sqrt(16))

# import 

# def jaccard(monzina1, monzina2):
#     monzina1 = set(monzina1)
#     monzina2 = set(monzina2)

#     prunik = monzina1.intersection(monzina2)
#     sjednoceni = monzina1.union(monzina2)

#     jindex = len(prunik) / len(sjednoceni)
#     jdistance = 1 - jindex
#     return jdistance
# if __name__ == "__main__":

#     mnozina1 = [1, 2, 2, 3, 3, 3]
#     mnozinha2 = [3, 4, 5, 5]

# d = jaccard(mnozina1, mnozinha2)
# print(d)

# from cviceni import jaccard

# if __name__ == "__main__":
#     data1 = ["aaa", "bbb", "ccc"]
#     data2 = ["bbb", "ccc", "ddd"]
#     data3 = ["ccc", "ddd", "eee"]

#     print