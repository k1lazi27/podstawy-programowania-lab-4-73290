# Zad. 3 - napisy

# a
imie = input("Podaj imię: ")
print("Witaj", imie)

# b
wiek = input("Podaj wiek: ")
print("Twój wiek to:", wiek)

# c
dane = input("Podaj imię i nazwisko: ").strip().split()
if len(dane) >= 2:
    inicjaly = dane[0][0].upper() + dane[1][0].upper()
    print("Inicjały:", inicjaly)
else:
    print("Za mało danych do inicjałów")

# d
tekst = input("Podaj łańcuch: ")
print(tekst * 5)

# e
s1 = input("Podaj pierwszy łańcuch: ")
s2 = input("Podaj drugi łańcuch: ")
s3 = s1 + s2
print("Połączone:", s3)

# f
a1 = input("Podaj pierwszy łańcuch: ")
a2 = input("Podaj drugi łańcuch: ")

pol1 = a1[:len(a1)//2]          # pierwsza połowa pierwszego
pol2 = a2[len(a2)//2:]          # druga połowa drugiego

a3 = pol1 + pol2
print("Wynik:", a3)