# Fase 5 - Fundamentos de Programación
# Problema 3: Inventario y reabastecimiento

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Calcula las unidades necesarias para alcanzar el stock mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def main():
    # Cada fila contiene: código, nombre, stock actual, stock mínimo requerido.
    inventario = [
        ["A001", "Arroz", 8, 15],
        ["A002", "Aceite", 20, 10],
        ["A003", "Azúcar", 4, 12],
        ["A004", "Café", 6, 6],
        ["A005", "Leche", 3, 10]
    ]

    print("INFORME DE REABASTECIMIENTO")
    print("-----------------------------------------------")
    print("{:<10} {:<15} {:>12}".format("Código", "Artículo", "Cantidad a pedir"))

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)

        print("{:<10} {:<15} {:>12}".format(codigo, nombre, cantidad_pedir))


if __name__ == "__main__":
    main()
