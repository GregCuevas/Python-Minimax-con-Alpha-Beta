"""
Algoritmo MINIMAX + ALPHA-BETA PRUNING
Ejercicio 1 - Árbol de búsqueda
Prof. Carlos B. Ogando M. - Introducción a la Inteligencia Artificial
GREGORY CUEVAS - OWNER
"""

import math

# ─────────────────────────────────────────────
# Estructura del árbol del Ejercicio 1
# ─────────────────────────────────────────────
#
#               ROOT (MAX)
#            /            \
#          A1              A2
#         (MIN)           (MIN)
#        /    \          /    \    \
#      A11   A12  A13 A14 A15  A21 A22 A23 A24 A25
#       |     |    |   |   |    |   |   |   |   |
#      13    11   19  11  10   15  12  10   2  12
#
# Según la imagen:
#   A1 (MIN) tiene hijos: A11(13), A12(11), A13(19), A14(11), A15(10)
#     Pero visualmente A1 agrupa: A11, A12 | A13, A14, A15
#   A2 (MIN) tiene hijos: A21(15), A22(12), A23(10), A24(2), A25(12)
#
# Interpretación correcta de la imagen:
#   Raíz (MAX) -> A1, A2
#   A1 (MIN) -> [A11=13, A12=11] y [A13=19, A14=11, A15=10]
#             (dos subgrupos bajo A1, los nodos naranja son los hijos directos de ROOT)
#
# Releyendo la imagen cuidadosamente:
#   - Nivel MAX: raíz (triángulo morado)
#   - Nivel MIN: A1 y A2 (triángulos naranjas) con aristas A1 y A2 desde la raíz
#   - Bajo A1: hijos A11,A12,A13,A14,A15 con valores 13,11,19,11,10
#   - Bajo A2: hijos A21,A22,A23,A24,A25 con valores 15,12,10,2,12

tree = {
    "ROOT": {"type": "MAX", "children": ["A1", "A2"]},
    "A1":   {"type": "MIN", "children": ["A11", "A12", "A13", "A14", "A15"]},
    "A2":   {"type": "MIN", "children": ["A21", "A22", "A23", "A24", "A25"]},
    # Hojas
    "A11":  {"type": "LEAF", "value": 13},
    "A12":  {"type": "LEAF", "value": 11},
    "A13":  {"type": "LEAF", "value": 19},
    "A14":  {"type": "LEAF", "value": 11},
    "A15":  {"type": "LEAF", "value": 10},
    "A21":  {"type": "LEAF", "value": 15},
    "A22":  {"type": "LEAF", "value": 12},
    "A23":  {"type": "LEAF", "value": 10},
    "A24":  {"type": "LEAF", "value":  2},
    "A25":  {"type": "LEAF", "value": 12},
}

pruned_nodes = []   # nodos que fueron podados
visited_nodes = []  # orden de visita


def minimax_ab(node, alpha, beta, tree, depth=0):
    """
    Minimax con Alpha-Beta Pruning.
    Retorna el valor minimax del nodo.
    """
    info = tree[node]
    visited_nodes.append(node)

    # Caso base: nodo hoja
    if info["type"] == "LEAF":
        val = info["value"]
        print(f"{'  ' * depth}[HOJA] {node} = {val}")
        return val

    children = info["children"]

    if info["type"] == "MAX":
        value = -math.inf
        print(f"{'  ' * depth}[MAX] {node}  α={alpha}  β={beta}")
        for child in children:
            child_val = minimax_ab(child, alpha, beta, tree, depth + 1)
            if child_val > value:
                value = child_val
            if value > alpha:
                alpha = value
            if alpha >= beta:
                # Podar los hermanos restantes
                remaining = children[children.index(child) + 1:]
                pruned_nodes.extend(remaining)
                print(f"{'  ' * depth}  ✂ PODA β en {node}: α={alpha} >= β={beta}  → podados: {remaining}")
                break
        print(f"{'  ' * depth}  → {node} valor MAX = {value}")
        return value

    else:  # MIN
        value = math.inf
        print(f"{'  ' * depth}[MIN] {node}  α={alpha}  β={beta}")
        for child in children:
            child_val = minimax_ab(child, alpha, beta, tree, depth + 1)
            if child_val < value:
                value = child_val
            if value < beta:
                beta = value
            if alpha >= beta:
                remaining = children[children.index(child) + 1:]
                pruned_nodes.extend(remaining)
                print(f"{'  ' * depth}  ✂ PODA α en {node}: α={alpha} >= β={beta}  → podados: {remaining}")
                break
        print(f"{'  ' * depth}  → {node} valor MIN = {value}")
        return value


# ─────────────────────────────────────────────
# Ejecución
# ─────────────────────────────────────────────
print("=" * 60)
print("  ALGORITMO MINIMAX + ALPHA-BETA PRUNING")
print("  Ejercicio 1 - Prof. Carlos B. Ogando M.")
print("=" * 60)
print()
print("Árbol:")
print("  ROOT (MAX)")
print("  ├── A1 (MIN) → A11=13, A12=11, A13=19, A14=11, A15=10")
print("  └── A2 (MIN) → A21=15, A22=12, A23=10, A24=2,  A25=12")
print()
print("Ejecución paso a paso:")
print("-" * 60)

root_value = minimax_ab("ROOT", -math.inf, math.inf, tree)

print()
print("=" * 60)
print("  RESULTADOS")
print("=" * 60)

# Determinar cuál hijo de ROOT tiene ese valor → jugada óptima
best_move = None
for child in tree["ROOT"]["children"]:
    child_info = tree[child]
    child_val = min(tree[leaf]["value"] for leaf in child_info["children"])
    if child_val == root_value:
        best_move = child
        break

print(f"\n  ✅ Valor máximo en la raíz (ROOT): {root_value}")
print(f"  🎯 Jugada óptima del jugador MAX   : {best_move}")
print(f"  ✂  Nodos podados por alpha-beta    : {pruned_nodes if pruned_nodes else 'Ninguno'}")

print()
print("  Valores calculados por nodo:")
print(f"    A1  (MIN) = min(13, 11, 19, 11, 10) = {min(13,11,19,11,10)}")
print(f"    A2  (MIN) = min(15, 12, 10,  2, 12) = {min(15,12,10,2,12)}")
print(f"    ROOT(MAX) = max({min(13,11,19,11,10)}, {min(15,12,10,2,12)}) = {max(min(13,11,19,11,10), min(15,12,10,2,12))}")

print()
print("  Análisis Alpha-Beta:")
print("    • ROOT empieza con α=-∞, β=+∞")
print("    • A1 devuelve 10  → α en ROOT se actualiza a 10")
print("    • A2 explora A21=15, A22=12, A23=10 → valor parcial=10")
print("    • En A2: α(10) >= β actual → poda A24 y A25")
print("    • ROOT(MAX) = max(10, 10) = 10")

print()
print("=" * 60)
print("  RESUMEN FINAL")
print("=" * 60)
print(f"  • Jugada óptima (nombre del nodo) : {best_move}")
print(f"  • Valor máximo en la raíz         : {root_value}")
print(f"  • Nodos cortados/podados          : {pruned_nodes if pruned_nodes else 'Ninguno'}")
print("=" * 60)
