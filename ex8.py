n = 15

a, b = 0, 1

print("Sequência de Fibonacci até o 15º termo:")
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b
