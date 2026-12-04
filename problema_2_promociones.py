# Fase 5 - Evaluación Final POA
# Curso: Fundamentos de Programación
# Problema 2: Aplicación de promociones en el menú de un restaurante

def calcular_precio_final(producto, categoria_objetivo, umbral_precio):
    """
    Calcula el precio final de un producto.
    Aplica un descuento del 15 % cuando el producto pertenece
    a la categoría objetivo y su precio base supera el umbral.
    """
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    if categoria == categoria_objetivo and precio_base > umbral_precio:
        precio_final = precio_base * 0.85
    else:
        precio_final = precio_base

    return precio_final


# Matriz con seis productos de diferentes categorías.
# Cada fila contiene: [Nombre del producto, Categoría, Precio base]
menu = [
    ["Hamburguesa clásica", "Comidas", 18000],
    ["Pizza personal", "Comidas", 22000],
    ["Limonada natural", "Bebidas", 8000],
    ["Jugo de naranja", "Bebidas", 12000],
    ["Brownie", "Postres", 9000],
    ["Cheesecake", "Postres", 15000]
]

# Condiciones de la promoción
categoria_objetivo = "Bebidas"
umbral_precio = 10000

print("=" * 66)
print("          INFORME DE PROMOCIONES DEL RESTAURANTE")
print("=" * 66)
print(f"Promoción: 15 % de descuento en la categoría {categoria_objetivo}")
print(f"Condición: precio base mayor a ${umbral_precio:,.0f}")
print("-" * 66)
print(f"{'PRODUCTO':<23}{'PRECIO BASE':>16}{'PRECIO FINAL':>20}")
print("-" * 66)

# Recorrer la matriz y mostrar el precio de cada producto.
for producto in menu:
    precio_final = calcular_precio_final(
        producto, categoria_objetivo, umbral_precio
    )

    print(
        f"{producto[0]:<23}"
        f"${producto[2]:>14,.0f}"
        f"${precio_final:>18,.0f}"
    )

print("-" * 66)
print("Proceso finalizado.")

input("\nPresione Enter para finalizar...")