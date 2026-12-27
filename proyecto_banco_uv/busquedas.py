from __future__ import annotations
import math
from typing import Any, Optional
from lista_doble import ListaDobleClientes, NodoCliente


def busqueda_lineal_lista(
    lista: ListaDobleClientes, documento: str
) -> tuple[Optional[NodoCliente], dict[str, int]]:
    nodo, pasos = lista.buscar_por_documento(documento)
    return nodo, {"comparaciones": pasos}


def busqueda_binaria_ordenada(
    arr: list[tuple[str, Any]], clave: str, pasos: dict[str, int] | None = None
) -> tuple[Any | None, dict[str, int]]:
   
    """Búsqueda binaria DyV sobre una lista de tuplas (clave_ordenada, payload)."""
    if pasos is None:
        pasos = {"comparaciones": 0, "llamados": 0}
    if not arr:
        return None, pasos

    pasos["llamados"] += 1
    pasos["comparaciones"] += 1
    mid = len(arr) // 2
    clave_mid, valor_mid = arr[mid]

    if clave_mid == clave:
        return valor_mid, pasos
    if clave < clave_mid:
        return busqueda_binaria_ordenada(arr[:mid], clave, pasos)
    return busqueda_binaria_ordenada(arr[mid + 1 :], clave, pasos)


def tabla_comparativa_empirica(lista: ListaDobleClientes) -> list[dict[str, Any]]:
    nodos = lista.a_lista_python()
    n = len(nodos)
    if n == 0:
        return []

    # Peor caso lineal: buscar documento inexistente
    _, stats_lineal = busqueda_lineal_lista(lista, "NO_EXISTE_999999")

    # Arreglo ordenado por documento para búsqueda binaria
    ordenados = sorted([(nd.documento, nd) for nd in nodos], key=lambda x: x[0])
    objetivo_bin = ordenados[-1][0]
    _, stats_bin = busqueda_binaria_ordenada(ordenados, objetivo_bin)

    log2_n = math.log2(n) if n > 1 else 0.0
    return [
        {
            "n": n,
            "log2_n": round(log2_n, 2),
            "lineal_peor_pasos": stats_lineal["comparaciones"],
            "binaria_pasos": stats_bin["comparaciones"],
            "ratio_lineal_n": round(stats_lineal["comparaciones"] / n, 2),
            "ratio_bin_log2": (
                round(stats_bin["comparaciones"] / log2_n, 2) if log2_n > 0 else 0.0
            ),
        }
    ]