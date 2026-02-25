#tupla


conta_cliente= int(input("digite o número da conta: "))
conta_nome= input("digite o seu nome: ")
conta_saldo= float(input("digite o saldo: "))

conta= (conta_cliente, conta_nome, conta_saldo)

print(conta)
print(conta[1])
print(conta[2])