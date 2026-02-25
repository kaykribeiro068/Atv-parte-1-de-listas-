estoque = []

print("Estoque")

estoque.append(int(input("Quantidade do produto 1 em estoque: ")))
estoque.append(int(input("Quantidade do produto 2 em estoque: ")))
estoque.append(int(input("Quantidade do produto 3 em estoque: ")))
estoque.append(int(input("Quantidade do produto 4 em estoque: ")))

print("Lista de estoque: ", estoque)



print("produto 1: ", estoque[0])
print("produto 4: ", estoque[3])

valor_total = sum(estoque)
print("Valor total dos produtos no estoque: ", valor_total)
