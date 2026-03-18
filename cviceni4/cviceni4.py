import random

secret = random.randint(1,20)
a = 0

while a != secret:
    a = input("Hádej číslo od 1 do 20: ")

    try:
        a = int(a)

        if a > secret:
            print("Nižší!!!")
            continue

        if a < secret:
            print("Vyšší!!!")
            continue
    except ValueError:
        print("Neplatné číslo.")

print(f"Uhádnuli jste číslo {secret}!!!")















# prodeje = {"leden": 120, "unor": 95, "brezen": 140}
# celkem = 0
# nej = 0
# for key, value in prodeje.items():
#
#     print(f"{key}: {value} ks")
#
#     celkem = sum(prodeje.values())
#     print(f"Celkem: {celkem}")
#
#     for key, value in prodeje.items():
#         if value > nej:
#             nej = value
#             a = key
#
#     print(f"{a}: {prodeje[a]}")




# book = {"title": "1984","author": "George Orwell", "year": 1949}
# print(book["title"])
# book["title"] = 1950
# book["available"] = True
#
# print(book["title"])
# print(book["available"])


# patient = {"name": "Jan", "age": 45, "diagnosis": "Diabetes"}
#
# # Varianta 1: Přes klíče (výchozí chování)
# for key in patient:
#     print(key)
#
# # Varianta 2: Explicitně pomocí .keys()
# for key in patient.keys():
#     print(key)
#
# for value in patient.values():
#     print(value)
#
# for key, value in patient.items():
#     print(f"{key}: {value}")












# # Prázdný slovník
# patient = {}
#
# # Přidávání hodnot do prázdného slovníku
# patient["name"] = "Jan Novák"
# patient["age"] = 45
# patient["diagnosis"] = "Diabetes"
#
# print(patient)
# # {'name': 'Jan Novák', 'age': 45, 'diagnosis': 'Diabetes'}
#
# # Nebo rovnou s hodnotami
# lab_results = {
#     "hemoglobin": 14.5,
#     "leukocytes": 8.2,
#     "thrombocytes": 250
# }
#
#
# # Jeden slovník - přímé párování klíč→hodnota
# patients = {
#     "P001": "Jan Novák",
#     "P002": "Marie Svobodová",
#     "P003": "Petr Dvořák"
# }
#
# # Přímý přístup pomocí klíče - JEDNODUCHÉ!
# name = patients["P002"] # "Marie Svobodová"
# print(f"Pacient P002: {name}")







# diagnozy = ["I10", "E11", "I10", "J45", "E11", "N39"]
# print(set(diagnozy))
# if "J45" in set(diagnozy):
#     print("Je tam")
#
#
#
# hashtagy_a = {"python", "programovani", "ai", "tips"}
# hashtagy_b = {"ai", "data", "python", "vizualizace"}
#
# print(hashtagy_a|hashtagy_b)
# print(hashtagy_a&hashtagy_b)
# print(hashtagy_a-hashtagy_b)






# kody_oddeleni = {"A", "B", "A", "C"}
# print(kody_oddeleni)  # {'A', 'B', 'C'} (pořadí se může lišit)
#
# if "A" in kody_oddeleni:
#    print("Oddělení A existuje")


# alergie_pacient_a = {"penicilin", "latex", "pyl"}
# alergie_pacient_b = {"latex", "orechy"}
#
# sjednoceni = alergie_pacient_a | alergie_pacient_b   # všechny alergie PRAVY alt + W
# prunik = alergie_pacient_a & alergie_pacient_b       # společné alergie PRAVY alt + C
# rozdil = alergie_pacient_a - alergie_pacient_b       # jen u pacienta A
#
# print(sjednoceni)
# print(prunik)
# print(rozdil)
#
# # Stejné operace pomocí metod
# sjednoceni_metoda = alergie_pacient_a.union(alergie_pacient_b)
# prunik_metoda = alergie_pacient_a.intersection(alergie_pacient_b)
# rozdil_metoda = alergie_pacient_a.difference(alergie_pacient_b)
#
# print(sjednoceni_metoda)
# print(prunik_metoda)
# print(rozdil_metoda)







# numbers = [4, 9, 5, 6, 8, 2, 3]
# i = len(numbers)
#
# e = 0
#
# while e < i:
#
#     if numbers[e] % 3 == 0:
#         e += 1
#         continue
#
#     if numbers[e] == 7:
#         print("Skolčil kvůli 7.")
#         break
#
#     print(numbers[e])
#     e += 1
#
# if e == i:
#     print("Došel na konec seznamu")





















# heart_rate = 120
#
# while heart_rate >= 60:
#     print(f"Tep: {heart_rate} bpm")
#     heart_rate -= 5
#
#
# print("Tep normalizován.")


# counter = 0
#
# while counter < 10:
#     print(counter)
#
#     if counter == 5:
#         print("Našli jsme 5, končíme!")
#         break # Ukončí cyklus
#
#     counter += 1
#
# print("Konec") # Sem skočí po break
#
#
#
# counter = 0
#
# while counter < 5:
#     counter += 1 # Důležité dát PŘED continue!
#
#     if counter == 3:
#         print("Přeskakuji 3")
#         continue # Přeskočí zbytek, vrátí se na while
#
#     print(f"Číslo: {counter}")
#
# print("Konec")















# age = -1
#
# while age < 0 or age > 120:
#     age_str = input("Zadej věk (0-120): ")
#     try:
#         age = int(age_str)
#     except ValueError:
#         print("Zadej prosím celé číslo.")
#         continue
#
# print(f"Věk {age} přijat")



#
# counter = 5
#
# while counter > 0:
#     print(f"Odpočet: {counter}")
#     counter -= 1 # Důležité! Snížíme counter
#
# print("Start!")


















# weight_text = input("Zadej váhu pacienta (kg): ")
# dose_per_kg = 5  # mg/kg
#
# try:
#     weight = float(weight_text)
#     dose = weight * dose_per_kg
#     print(f"Dávka léku: {dose} mg")
# except ValueError:
#     print("Chyba: Zadej prosím platné číslo.")


# try:
#     number_text = input("Zadej číslo: ")
#     number = int(number_text)
#     print(number * 2)
# except ValueError:
#     print("Neplatné číslo.")
