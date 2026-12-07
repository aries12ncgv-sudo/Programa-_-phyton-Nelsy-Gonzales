# ==============================================================================
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema 3: Control de inventario y cálculo de reabastecimiento
# ==============================================================================


def calcular_cantidad_pedir(stock_actual: int, stock_minimo: int) -> int:
    """
    Calcula la cantidad exacta a solicitar de un artículo.
    - Si stock_actual < stock_minimo: retorna (stock_minimo - stock_actual)
    - Si stock_actual >= stock_minimo: retorna 0
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def generar_reporte_reabastecimiento(matriz_inventario: list) -> None:
    """
    Recorre la matriz de inventario, calcula el pedido de cada artículo
    y muestra el informe de reabastecimiento en consola.
    """
    print("=" * 62)
    print("      INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 62)
    print(f"{'Código':<10} {'Artículo':<24} {'Actual':<8} {'Mínimo':<8} {'A Pedir':<8}")
    print("-" * 62)

    total_unidades_pedir = 0

    for fila in matriz_inventario:
        codigo = fila[0]
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        total_unidades_pedir += cantidad_pedir

        print(f"{codigo:<10} {nombre:<24} {stock_actual:<8} {stock_minimo:<8} {cantidad_pedir:<8}")

    print("-" * 62)
    print(f"Total de unidades a solicitar en el pedido: {total_unidades_pedir}")
    print("=" * 62)


def main():
    # Matriz de inventario: [Código, Nombre del artículo, Stock actual, Stock mínimo requerido]
    # Incluye 6 artículos (cumple requisito de al menos 5 artículos)
    inventario = [
        ["ART-01", "Teclado Mecánico USB", 12, 20],
        ["ART-02", "Mouse Óptico Inalámbrico", 35, 25],
        ["ART-03", "Monitor LED 24 Pulgadas", 5, 10],
        ["ART-04", "Cable HDMI 2 Metros", 18, 18],
        ["ART-05", "Diadema con Micrófono", 4, 15],
        ["ART-06", "Memoria USB 64 GB", 40, 30]
    ]

    generar_reporte_reabastecimiento(inventario)


if __name__ == "__main__":
    main()