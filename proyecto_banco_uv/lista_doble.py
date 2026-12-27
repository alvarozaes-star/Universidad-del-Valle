from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Callable, Optional


@dataclass
class NodoCliente:
    id: int
    documento: str
    apellidos: str
    nombres: str
    correo: str
    cuentas: list[dict[str, Any]] = field(default_factory=list)
    prev: Optional["NodoCliente"] = None
    next: Optional["NodoCliente"] = None

    @property
    def nombre_completo(self) -> str:
        return f"{self.apellidos}, {self.nombres}"

    @property
    def saldo_total(self) -> float:
        return sum(float(c["saldo"]) for c in self.cuentas)


class ListaDobleClientes:
    def __init__(self) -> None:
        self.cabeza: Optional[NodoCliente] = None
        self.cola: Optional[NodoCliente] = None
        self.tamano: int = 0

    def insertar_final(self, nodo: NodoCliente) -> None:
        nodo.prev = self.cola
        nodo.next = None
        if self.cola is None:
            self.cabeza = self.cola = nodo
        else:
            self.cola.next = nodo
            self.cola = nodo
        self.tamano += 1

    def cargar_desde_registros(self, registros: list[dict[str, Any]]) -> None:
        self.cabeza = self.cola = None
        self.tamano = 0
        for r in registros:
            nodo = NodoCliente(
                id=int(r["id"]),
                documento=str(r["documento"]),
                apellidos=str(r["apellidos"]),
                nombres=str(r["nombres"]),
                correo=str(r["correo"]),
                cuentas=list(r.get("cuentas", [])),
            )
            self.insertar_final(nodo)

    def recorrer_adelante(self) -> tuple[list[NodoCliente], int]:
        nodos: list[NodoCliente] = []
        pasos = 0
        actual = self.cabeza
        while actual is not None:
            pasos += 1
            nodos.append(actual)
            actual = actual.next
        return nodos, pasos

    def recorrer_atras(self) -> tuple[list[NodoCliente], int]:
        nodos: list[NodoCliente] = []
        pasos = 0
        actual = self.cola
        while actual is not None:
            pasos += 1
            nodos.append(actual)
            actual = actual.prev
        return nodos, pasos

    def buscar_por_documento(self, documento: str) -> tuple[Optional[NodoCliente], int]:
        pasos = 0
        actual = self.cabeza
        objetivo = documento.strip()
        while actual is not None:
            pasos += 1
            if actual.documento == objetivo:
                return actual, pasos
            actual = actual.next
        return None, pasos

    def eliminar_por_documento(
        self,
        documento: str,
        confirmar_fn: Callable[[NodoCliente], bool],
    ) -> tuple[bool, str]:
        nodo, _ = self.buscar_por_documento(documento)
        if nodo is None:
            return False, "Cliente no encontrado en la lista."
        if not confirmar_fn(nodo):
            return False, "Eliminación cancelada por el usuario."

        if nodo.prev is not None:
            nodo.prev.next = nodo.next
        else:
            self.cabeza = nodo.next

        if nodo.next is not None:
            nodo.next.prev = nodo.prev
        else:
            self.cola = nodo.prev

        nodo.prev = nodo.next = None
        self.tamano -= 1
        return True, f"Cliente {nodo.nombre_completo} eliminado de memoria."

    def a_lista_python(self) -> list[NodoCliente]:
        nodos, _ = self.recorrer_adelante()
        return nodos