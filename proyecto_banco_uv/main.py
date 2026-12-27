from __future__ import annotations

from pathlib import Path

from analisis_teorico import mostrar_resumen_ada
from busquedas import (
    busqueda_binaria_ordenada,
    busqueda_lineal_lista,
    tabla_comparativa_empirica,
)
from db.crear_bd import (
    DB_PATH,
    consultar_movimientos,
    eliminar_cliente_bd,
    inicializar_bd,
    insertar_cliente_bd,
    obtener_clientes_con_cuentas,
    registrar_movimiento,
)
from lista_doble import ListaDobleClientes, NodoCliente
from merge_sort import exportar_clientes_csv, merge_sort_dyv

SALIDA_CSV = Path(__file__).resolve().parent / "salida" / "clientes_ordenados.csv"


def mostrar_cliente(nodo: NodoCliente) -> None:
    print(f"\n[{nodo.documento}] {nodo.nombre_completo} | {nodo.correo}")
    if not nodo.cuentas:
        print("  Sin cuentas asociadas.")
    for c in nodo.cuentas:
        print(f"  - {c['numero_cuenta']} ({c['tipo']}): ${c['saldo']:,.2f}")
    print(f"  Saldo total: ${nodo.saldo_total:,.2f}")


def pedir_confirmacion(nodo: NodoCliente) -> bool:
    resp = input(
        f"¿Confirmas eliminar a {nodo.nombre_completo} (doc {nodo.documento})? (s/n): "
    ).strip().lower()
    return resp == "s"


def main() -> None:
    inicializar_bd()
    lista = ListaDobleClientes()
    lista.cargar_desde_registros(obtener_clientes_con_cuentas(DB_PATH))

    while True:
        print("\n=== BANCO UV — ADA ===")
        print(f"Clientes en memoria: {lista.tamano} | BD: {DB_PATH.name}")
        print("1. Recorrer lista doble (adelante / atrás)")
        print("2. Consultar cliente por documento")
        print("3. Agregar cliente + cuenta (BD y lista)")
        print("4. Eliminar cliente con confirmación (s/n)")
        print("5. Búsqueda lineal vs. binaria + medición empírica")
        print("6. Ordenar con Merge Sort y exportar CSV")
        print("7. Mostrar Teorema Maestro / tabla teórica (Módulo E)")
        print("8. Depósito / retiro e historial")
        print("0. Salir")

        op = input("Elige una opción: ").strip()

        if op == "1":
            sentido = input("Dirección (a=adelante, r=atrás): ").strip().lower()
            nodos, pasos = (
                lista.recorrer_atras() if sentido == "r" else lista.recorrer_adelante()
            )
            for nd in nodos[:10]:
                print(f"  {nd.documento} - {nd.nombre_completo} (${nd.saldo_total:,.2f})")
            print(f"Mostrados 10 de {len(nodos)} | pasos recorridos: {pasos}")

        elif op == "2":
            doc = input("Documento a consultar: ").strip()
            nodo, pasos = lista.buscar_por_documento(doc)
            if nodo:
                mostrar_cliente(nodo)
            else:
                print("No encontrado.")
            print(f"Pasos: {pasos}")

        elif op == "3":
            doc = input("Documento: ").strip()
            ape = input("Apellidos: ").strip()
            nom = input("Nombres: ").strip()
            correo = input("Correo: ").strip()
            tipo = input("Tipo cuenta (AHORROS/CORRIENTE): ").strip().upper()
            saldo = float(input("Saldo inicial: ").strip() or "0")
            try:
                insertar_cliente_bd(doc, ape, nom, correo, tipo, saldo)
                lista.cargar_desde_registros(obtener_clientes_con_cuentas(DB_PATH))
                print("Cliente registrado y recargado.")
            except Exception as exc:
                print(f"Error al insertar: {exc}")

        elif op == "4":
            doc = input("Documento a eliminar: ").strip()
            ok, msg = lista.eliminar_por_documento(doc, pedir_confirmacion)
            if ok:
                eliminar_cliente_bd(doc)
            print(msg)

        elif op == "5":
            doc = input("Documento a buscar: ").strip()
            nodo_l, st_l = busqueda_lineal_lista(lista, doc)
            ordenados = sorted(
                [(nd.documento, nd) for nd in lista.a_lista_python()],
                key=lambda x: x[0],
            )
            nodo_b, st_b = busqueda_binaria_ordenada(ordenados, doc)
            print(f"Lineal -> encontrado={nodo_l is not None}, pasos={st_l['comparaciones']}")
            print(f"Binaria -> encontrado={nodo_b is not None}, pasos={st_b['comparaciones']}")
            for fila in tabla_comparativa_empirica(lista):
                print("Empírico:", fila)

        elif op == "6":
            criterio = input("Ordenar por (1=apellidos+nombres, 2=saldo total): ").strip()
            clave_fn = (
                (lambda nd: nd.saldo_total)
                if criterio == "2"
                else (lambda nd: f"{nd.apellidos} {nd.nombres}".lower())
            )
            ordenados, stats = merge_sort_dyv(lista.a_lista_python(), clave_fn)
            ruta = exportar_clientes_csv(ordenados, SALIDA_CSV)
            print(f"Merge Sort listo | stats={stats} | CSV: {ruta}")

        elif op == "7":
            mostrar_resumen_ada()

        elif op == "8":
            nro = input("Número de cuenta: ").strip()
            sub = input("1=Depósito, 2=Retiro, 3=Ver historial: ").strip()
            if sub in ("1", "2"):
                monto = float(input("Monto: ").strip())
                tipo = "DEPOSITO" if sub == "1" else "RETIRO"
                ok, msg = registrar_movimiento(nro, tipo, monto)
                if ok:
                    lista.cargar_desde_registros(obtener_clientes_con_cuentas(DB_PATH))
                print(msg)
            elif sub == "3":
                for mov in consultar_movimientos(nro):
                    print(mov)

        elif op == "0":
            break
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()