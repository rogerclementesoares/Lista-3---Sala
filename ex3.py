numero_str = input("Digite o número para a tabuada: ")

numero = int(numero_str)

print(f"\nTabuada do {numero}:")

for i in range(1, 11):
  resultado = numero * i
  print(f"{numero} x {i} = {resultado}")
