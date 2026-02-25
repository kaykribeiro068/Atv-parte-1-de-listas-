produtos = []

print("produtos")

produtos.append(input("Produto 1: "))
produtos.append(input("Produto 2: "))
produtos.append(input("Produto 3: "))
produtos.append(input("Produto 4: "))

print("Lista de produtos: ", produtos)

preços = []

print("preços")

preços.append(float(input("Preço do produto 1: ")))
preços.append(float(input("Preço do produto 2: ")))
preços.append(float(input("Preço do produto 3: ")))
preços.append(float(input("Preço do produto 4: ")))

print("Lista de preços: ", preços)

valor_total = sum(preços)
print("Valor total: ", valor_total)

print("Produto 1: ", produtos[0])
print("Preço: ", preços[0])


print("Produto 4: ", produtos[3])
print("Preço: ", preços[3])


print("Digite um novo produto: ", end="")
produtos[1] = input()

print(produtos)