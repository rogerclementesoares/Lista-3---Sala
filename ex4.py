n = int(input("Digite um número inteiro entre 1 e 50: "))

if n >= 1 and n <= 50:
  produto = n
  
  while produto < 250:
    print(produto)
    produto = produto * 3
else:
  print("Por favor, digite um número entre 1 e 50.")
