from __future__ import annotations
import random
import sqlite3
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "db" / "banco.db"
SCHEMA_PATH = BASE_DIR / "db" / "sql" / "banco_tabla.sql"
DATOS_PATH = BASE_DIR / "db" / "sql" / "banco_datos.sql"

APELLIDOS_BASE = [
    "Quintero", "Mosquera", "Caicedo", "Rojas", "Gómez", "Vargas", "Lozano",
    "Cardona", "Castaño", "Paredes", "Navarro", "Salazar", "Mendoza", "Ortiz",
]
NOMBRES_BASE = [
    "Valentina", "Mateo", "Sofía", "Sebastián", "Camila", "Andrés", "Mariana",
    "Tomás", "Isabella", "Alejandro", "Daniela", "Samuel", "Laura", "Diego",
]


def conectar(db_path: Path = DB_PATH) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def inicializar_bd(min_clientes: int = 55, seed: int = 2026) -> Path:
    conn = conectar()
    try:
        with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
            conn.executescript(f.read())
        if DATOS_PATH.exists():
            with open(DATOS_PATH, "r", encoding="utf-8") as f:
                conn.executescript(f.read())
        generar_clientes_faltantes(conn, objetivo=min_clientes, seed=seed)
        conn.commit()
    finally:
        conn.close()
    return DB_PATH


def generar_clientes_faltantes(
    conn: sqlite3.Connection, objetivo: int = 55, seed: int = 2026
) -> int:
    actual = conn.execute("SELECT COUNT(*) AS total FROM clientes").fetchone()["total"]
    if actual >= objetivo:
        return 0

    rng = random.Random(seed)
    insertados = 0
    indice = 10010004

    while actual + insertados < objetivo:
        doc = str(indice)
        indice += 1
        existe = conn.execute(
            "SELECT 1 FROM clientes WHERE documento = ?", (doc,)
        ).fetchone()
        if existe:
            continue

        apellido = f"{rng.choice(APELLIDOS_BASE)} {rng.choice(APELLIDOS_BASE)}"
        nombre = rng.choice(NOMBRES_BASE)
        correo = f"cliente.{doc}@bancouv.edu.co"

        cur = conn.execute(
            "INSERT INTO clientes (documento, apellidos, nombres, correo) VALUES (?, ?, ?, ?)",
            (doc, apellido, nombre, correo),
        )
        cliente_id = cur.lastrowid

        num_cuentas = 2 if insertados % 3 == 0 else 1
        for k in range(num_cuentas):
            tipo = "AHORROS" if (insertados + k) % 2 == 0 else "CORRIENTE"
            pref = "AH" if tipo == "AHORROS" else "CC"
            nro_cuenta = f"{pref}-{cliente_id:04d}{k + 1}"
            saldo = round(rng.uniform(150_000, 9_500_000), 2)
            conn.execute(
                "INSERT INTO cuentas (numero_cuenta, cliente_id, tipo, saldo) VALUES (?, ?, ?, ?)",
                (nro_cuenta, cliente_id, tipo, saldo),
            )
        insertados += 1

    return insertados


def obtener_clientes_con_cuentas(db_path: Path = DB_PATH) -> list[dict[str, Any]]:
    conn = conectar(db_path)
    try:
        clientes_rows = conn.execute(
            "SELECT id, documento, apellidos, nombres, correo FROM clientes ORDER BY id ASC"
        ).fetchall()
        cuentas_rows = conn.execute(
            "SELECT id, numero_cuenta, cliente_id, tipo, saldo FROM cuentas ORDER BY id ASC"
        ).fetchall()
    finally:
        conn.close()

    cuentas_por_cliente: dict[int, list[dict[str, Any]]] = {}
    for c in cuentas_rows:
        cuentas_por_cliente.setdefault(c["cliente_id"], []).append(
            {
                "id": c["id"],
                "numero_cuenta": c["numero_cuenta"],
                "tipo": c["tipo"],
                "saldo": float(c["saldo"]),
            }
        )

    resultado: list[dict[str, Any]] = []
    for cl in clientes_rows:
        resultado.append(
            {
                "id": cl["id"],
                "documento": cl["documento"],
                "apellidos": cl["apellidos"],
                "nombres": cl["nombres"],
                "correo": cl["correo"],
                "cuentas": cuentas_por_cliente.get(cl["id"], []),
            }
        )
    return resultado


def insertar_cliente_bd(
    documento: str,
    apellidos: str,
    nombres: str,
    correo: str,
    tipo_cuenta: str = "AHORROS",
    saldo_inicial: float = 0.0,
) -> int:
    tipo_cuenta = tipo_cuenta.upper()
    if tipo_cuenta not in ("AHORROS", "CORRIENTE"):
        raise ValueError("El tipo de cuenta debe ser AHORROS o CORRIENTE.")

    conn = conectar()
    try:
        cur = conn.execute(
            "INSERT INTO clientes (documento, apellidos, nombres, correo) VALUES (?, ?, ?, ?)",
            (documento.strip(), apellidos.strip(), nombres.strip(), correo.strip()),
        )
        cliente_id = int(cur.lastrowid)
        pref = "AH" if tipo_cuenta == "AHORROS" else "CC"
        nro_cuenta = f"{pref}-{cliente_id:04d}1"
        conn.execute(
            "INSERT INTO cuentas (numero_cuenta, cliente_id, tipo, saldo) VALUES (?, ?, ?, ?)",
            (nro_cuenta, cliente_id, tipo_cuenta, float(saldo_inicial)),
        )
        conn.commit()
        return cliente_id
    finally:
        conn.close()


def eliminar_cliente_bd(documento: str) -> bool:
    conn = conectar()
    try:
        cur = conn.execute("DELETE FROM clientes WHERE documento = ?", (documento.strip(),))
        conn.commit()
        return cur.rowcount > 0
    finally:
        conn.close()


def registrar_movimiento(
    numero_cuenta: str, tipo_mov: str, monto: float
) -> tuple[bool, str]:
    tipo_mov = tipo_mov.upper()
    if tipo_mov not in ("DEPOSITO", "RETIRO") or monto <= 0:
        return False, "Movimiento o monto inválido."

    conn = conectar()
    try:
        cta = conn.execute(
            "SELECT id, saldo FROM cuentas WHERE numero_cuenta = ?",
            (numero_cuenta.strip(),),
        ).fetchone()
        if not cta:
            return False, "Cuenta no encontrada."

        saldo_actual = float(cta["saldo"])
        if tipo_mov == "RETIRO" and saldo_actual < monto:
            return False, "Saldo insuficiente."

        nuevo_saldo = (
            saldo_actual + monto if tipo_mov == "DEPOSITO" else saldo_actual - monto
        )
        conn.execute(
            "UPDATE cuentas SET saldo = ? WHERE id = ?", (nuevo_saldo, cta["id"])
        )
        conn.execute(
            "INSERT INTO movimientos (cuenta_id, tipo_mov, monto, saldo_despues) VALUES (?, ?, ?, ?)",
            (cta["id"], tipo_mov, float(monto), nuevo_saldo),
        )
        conn.commit()
        return True, f"Nuevo saldo: ${nuevo_saldo:,.2f}"
    finally:
        conn.close()


def consultar_movimientos(numero_cuenta: str) -> list[dict[str, Any]]:
    conn = conectar()
    try:
        rows = conn.execute(
            """
            SELECT m.tipo_mov, m.monto, m.saldo_despues, m.fecha
            FROM movimientos m
            JOIN cuentas c ON c.id = m.cuenta_id
            WHERE c.numero_cuenta = ?
            ORDER BY m.id DESC
            """,
            (numero_cuenta.strip(),),
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


if __name__ == "__main__":
    ruta = inicializar_bd()
    print(f"Base de datos lista en: {ruta}")