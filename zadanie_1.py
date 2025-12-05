Moja_lista = [1, 17, 3, 5, 3, 4, 86, 90, 2, 21]
lista = [1, 2, 3, 4]

print(Moja_lista)

print(lista[0])
print(lista[-1])

print(len(Moja_lista))
print(max(Moja_lista))
print(min(Moja_lista))
print(sum(Moja_lista))
print(sorted(Moja_lista))

Moja_lista.append(6)
print(Moja_lista)

Moja_lista.insert(3, 5)
print(Moja_lista)

x = Moja_lista.pop()
print(x)
print(Moja_lista)

Moja_lista.reverse()
print(Moja_lista)

lista1 = [1, 17, 3, 5, 3, 4, 86, 90, 2, 21]
lista2 = [1, 2, 3, 4]

listaL = lista1 + lista2
print(listaL)

listaM = lista1 * 5
print(listaM)

n = 5
m = 3
k = 2

print(listaL[:n])
print(listaL[m:])
print(listaL[m:n:k])
print(listaL[::-1])