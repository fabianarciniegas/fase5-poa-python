# Autor: Jose Fabian Arciniegas Santa
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA: Problema 3 (Inventario y Reabastecimiento)


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir para un artículo.
    Si el stock actual es menor que el stock mínimo requerido, calcula la diferencia.
    De lo contrario, retorna 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def generar_informe_reabastecimiento(matriz_inventario):
    """
    Recorre la matriz de inventario e imprime el nombre de cada artículo
    junto con la cantidad exacta que debe ser solicitada.
    """
    print("=== INFORME DE REABASTECIMIENTO DE INVENTARIO ===")
    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_a_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(f"Artículo: {nombre} (Cód: {codigo}) -> Cantidad a solicitar: {cantidad_a_pedir}")


if __name__ == "__main__":
    # Matriz con formato: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-01", "Teclado Mecánico", 8, 15],
        ["ART-02", "Mouse Inalámbrico", 20, 15],
        ["ART-03", "Monitor 24 Pulgadas", 4, 10],
        ["ART-04", "Cable HDMI 2m", 12, 12],
        ["ART-05", "Memoria USB 64GB", 3, 10]
    ]

    generar_informe_reabastecimiento(inventario)
    
