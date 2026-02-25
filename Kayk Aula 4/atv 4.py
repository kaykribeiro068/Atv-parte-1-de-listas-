#tupla

emp_empresa= (input("digite o nome da empresa: "))
emp_cnpj= int(input("digite o CNPJ da empresa: "))
emp_cidade= (input("digite a cidade: "))

emp= (emp_empresa, emp_cnpj, emp_cidade)

print(emp)
print(emp[0])
print(emp[2])