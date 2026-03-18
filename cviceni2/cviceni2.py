


# rodne_cislo = str(input("Rodné číslo: "))
#
# rok = rodne_cislo[:2]
# mesic = rodne_cislo[2:4]
# den = rodne_cislo[4:6]
# message = den + "."+ mesic + "." + rok
# print(f"Datum narození: {message}")
# print(f"Datum: {den}.{mesic}.{rok}")




# words = ["Python", "je", "super"]
# sentence = " Ahhh ".join(words)
# print(sentence)  # "Python je super"


# cities = ["Praha", "Brno", "Ostrava", "Plzeň"]
#
# # Bez enumerate - ruční čítání:
# index = 0
# for city in cities:
#     print(f"{index + 1}. {city}")
#     index += 1
#
# # S enumerate - elegantnější:
# for i, city in enumerate(cities, start=1):
#     print(f"{i}. {city}")










zadani = "Diabetes;Hypertenze;Astma;Migrena"
dyagnosys = zadani.split(";")

for i, zaznam in enumerate(dyagnosys, start=1):
    print(f"{i}. {zaznam}")

















# # Rozdělení na seznam
# sentence = "Jablko,Hruška,Banán"
# fruits = sentence.split(",")
# print(fruits)  # ["Jablko", "Hruška", "Banán"]
#
# # Spojení seznamu
# words = ["Python", "je", "super"]
# sentence = " ".join(words)
# print(sentence)  # "Python je super"






# text = "Python is amazing. Python is fun!"
#
# # Hledání
# position = text.find("amazing")  # Vrátí index: 10
# position = text.find("Java")     # Vrátí -1 (nenalezeno)
#
# # Nahrazení
# new_text = text.replace("Python", "Programming")
# print(new_text)  # "Programming is amazing. Programming is fun!"
#
# # Počet výskytů
# count = text.count("Python")  # 2












# text = "Programming"
# for i in range(0, len(text), 2):  # 0, 2, 4, 6, ...
#     print(text[i])
# # Výstup: P, o, r, m, i, g
















# text = "Slytherin beats Gryffindor"
# #       0123456789
#
# team = text[0:9]   # "Slytherin"
# team = text[:9]    # Totéž (začátek lze vynechat)
# rest = text[9:]    # " beats Gryffindor" (konec lze vynechat)
# print(team)
# print(rest)
# print(team + rest)
#
# print(text[::2])  # vypíše každé druhé písmeno
# print(text[::-3])
# print(text[5:7:2])








# systola = input("Systolický tlak: ")
# diastola = input("Diastolický tlak: ")
# diastola = float(diastola)
# systola = float(systola)
# print(f"Střední arteriální tlak je: {(systola + 2 * diastola) / 3:.2f}")



# systola = float(input("Systolický tlak: "))
# diastola = float(input("Diastolický tlak: "))
#
# print(f"Střední arteriální tlak je: {(systola + 2 * diastola) / 3:.2f}")




















# bmi_weight = 75  # kg
# bmi_height = 1.80  # m
#
# # Výpočet přímo v f-stringu:
# print(f"BMI: {bmi_weight / (bmi_height ** 2):.4f}")    # Pocet DESETINNYCH MIST
# # "BMI: 23.1"
#
#
#
#
# a = 10
# b = 5
# print("Součet čísel:", a + b)       # "Součet: 15"
# print(f"Rozdíl: {a - b}")        # "Rozdíl: 5"
# print(f"Je a větší? {a > b}")    # "Je a větší? True"
# print(f"Délka jména: {len('Python')}")  # "Délka jména: 6"
















# greeting = "Dobrý den"
# name = "Paní/e"
# message = greeting+ ", " + name + "!"
# print(message)  # Dobrý den, Karle!
# print("-" * 20)
#
# nazev = input("Zadej název nemocnice: ")
# oddeleni = input("Zadej oddělení nemocnice: ")
#
# print("=" * len(nazev + oddeleni))
# message = "[" + nazev + "] - [" + oddeleni + "]"
# print(message)
# print("=" * len(nazev + oddeleni))






# heslo = input("Zadej heslo: ")
# delka = len(heslo)
#
# print(f"Tvoje heslo má {delka} znaků")
# if delka < 8:
#     print("Heslo je příliš krátké")






# print("TEPLOTA PACIENTA")
# temperature = input("Zadej teplotu (fahrenheit): ")
# temperature_desetinne = float(temperature)
# temperature_celsium = (temperature_desetinne - 32) * 5/9
#
# print(f"Teplota ve fahrenheitech je {temperature_desetinne} ")
# print(f"Teplota v celsiích je {temperature_celsium}.")






























# value = "123.56"
# print(type(value))
# print(isinstance(value, str))
# print(isinstance(value, bool))
#
#
# value_desetinne = float(value)
# print(isinstance(value, float))

# jmeno = input("Zadej své jméno: ")
# print(f"Ahoj, {jmeno}!")
#
# print("=== Registrace pacienta ===")
# name = input("Jméno: ")
# age = input("Věk: ")  # ⚠️ Vrací STRING, ne číslo!
# allergies = input("Alergie (oddělené čárkou): ")
#
# print(f"\nPacient: {name}")
# print(f"Věk: {age} let")
# print(f"Alergie: {allergies}")



















#print(int('1011001', 2))

# Python automaticky určí typ
# age = 25           # int
# price = 19.99      # float
# is_student = True  # bool
# name = "Alice"     # str
#
# # Ověření typu
# print(type(age))       # <class 'int'>
# print(isinstance(price, float))  #
#
# print(ord("ž"))

