imiona = ["Kasia", "Marek", "Ania", "Tomek"]

# a
imiona.sort()
print(imiona)

# b
imiona.append("Ola")
imiona.append("Piotr")
ostatnia = imiona.pop()
print(ostatnia)
print(imiona)

# c (pozycja 3 = indeks 2)
imiona.insert(2, "Bartek")
print(imiona)

# d
imiona.reverse()
imiona = imiona * 2
print(imiona)