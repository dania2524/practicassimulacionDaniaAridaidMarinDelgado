def cuadrado_medio(seed, n_digitos):
    # Elevar el número semilla al cuadrado
    cuadrado = str(seed ** 2).zfill(2 * n_digitos)  # Convierte el resultado a cadena y agrega ceros al inicio si faltan dígitos
    
    # Calcular desde dónde empezar a extraer los dígitos centrales
    inicio = (len(cuadrado) - n_digitos) // 2  # Se resta la cantidad deseada y se divide entre 2 para centrar
    
    # Extraer los n_digitos centrales del número cuadrado
    nuevo = int(cuadrado[inicio:inicio + n_digitos])  # Convierte esa parte central nuevamente a entero
    
    # Retornar el nuevo número generado
    return nuevo


semilla = 5730  # Número inicial o semilla
resultado = cuadrado_medio(semilla, 4)  # Genera un número de 4 dígitos usando el método del cuadrado medio
print("Nueva semilla:", resultado)  # muestra el resultado en la pantala