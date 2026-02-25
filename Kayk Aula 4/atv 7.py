
produtos = []

nome = input("Produto: ")
preco = float(input("Preço: "))
quantidade = int(input("Quantidade: "))

dados = (nome, preco)

qtd = {"quantidade": quantidade}

produtos.append((dados, qtd))

print(produtos)

