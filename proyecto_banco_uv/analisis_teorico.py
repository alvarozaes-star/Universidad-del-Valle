from __future__ import annotations

from teorema_maestro import imprimir_resultado, maestro_divisora, maestro_sustractiva


def mostrar_resumen_ada() -> None:
    r_bin = maestro_divisora(a=1, b=2, k=0)
    r_merge = maestro_divisora(a=2, b=2, k=1)
    r_lineal = maestro_sustractiva(a=1, c=1, k=0)

    imprimir_resultado(r_bin, "Búsqueda Binaria (DyV)")
    imprimir_resultado(r_merge, "Merge Sort (DyV)")
    imprimir_resultado(r_lineal, "Búsqueda Lineal (Sustractiva)")
    print("\nRecorrer Lista Doble")
    print("Iterativo sin subproblemas divisores ⇒ Θ(n) (acceso a extremos Θ(1))")