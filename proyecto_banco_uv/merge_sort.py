from __future__ import annotations
import csv
from pathlib import Path
from typing import Any, Callable
from lista_doble import NodoCliente


def _merge(
    izq: list[Any],
    der: list[Any],
    clave_fn: Callable[[Any], Any],
    contador: dict[str, int],
) -> list[Any]:
    i = j = 0
    salida: list[Any] = []
    while i < len(izq) and j < len(der):
        contador["ops"] += 1
        if clave_fn(izq[i]) <= clave_fn(der[j]):
            salida.append(izq[i])
            i += 1
        else:
            salida.append(der[j])
            j += 1
    salida.extend(izq[i:])
    salida.extend(der[j:])
    return salida


def merge_sort_dyv(
    items: list[Any],
    clave_fn: Callable[[Any], Any],
    contador: dict[str, int] | None = None,
) -> tuple[list[Any], dict[str, int]]:
    if contador is None:
        contador = {"ops": 0, "llamados": 0}
    contador["llamados"] += 1
    if len(items) <= 1:
        return list(items), contador

    mid = len(items) // 2
    izq, contador = merge_sort_dyv(items[:mid], clave_fn, contador)
    der, contador = merge_sort_dyv(items[mid:], clave_fn, contador)
    return _merge(izq, der, clave_fn, contador), contador


def exportar_clientes_csv(
    nodos_ordenados: list[NodoCliente], ruta_csv: Path
) -> Path:
    ruta_csv.parent.mkdir(parents=True, exist_ok=True)
    with open(ruta_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(
            ["documento", "apellidos", "nombres", "correo", "num_cuentas", "saldo_total"]
        )
        for nd in nodos_ordenados:
            writer.writerow(
                [
                    nd.documento,
                    nd.apellidos,
                    nd.nombres,
                    nd.correo,
                    len(nd.cuentas),
                    f"{nd.saldo_total:.2f}",
                ]
            )
    return ruta_csv