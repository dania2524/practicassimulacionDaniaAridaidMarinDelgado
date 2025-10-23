
print("Método de Congruencia Lineal")

x = 2   # semilla X0
a = 3  # constante multiplicativa
c = 7   # constante de incremento
m = 500000  # módulo

print("Semilla inicial:", x)
print("")


for i in range(50):  
    x = (a * x + c) % m
    print(f"X{i+1}:", x)