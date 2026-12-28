"""Gestor de suministros y raciones de un ejercicio.

Calcula cuántas raciones y cuánta agua hacen falta según personal y días,
añade una reserva de seguridad y comprueba si el stock alcanza o cuánto falta.
"""
import math

RACIONES_POR_DIA = 3
AGUA_LITROS_POR_DIA = 3.5  # consumo básico por persona en clima cálido


def necesidades(personal, dias, reserva_pct=10):
    if personal <= 0 or dias <= 0:
        raise ValueError("personal y dias deben ser positivos")
    factor = 1 + reserva_pct / 100
    return {
        "raciones": math.ceil(personal * dias * RACIONES_POR_DIA * factor),
        "agua_litros": math.ceil(personal * dias * AGUA_LITROS_POR_DIA * factor),
    }


def revisar_stock(personal, dias, stock_raciones, stock_agua, reserva_pct=10):
    nec = necesidades(personal, dias, reserva_pct)
    return {
        **nec,
        "faltan_raciones": max(0, nec["raciones"] - stock_raciones),
        "faltan_agua_litros": max(0, nec["agua_litros"] - stock_agua),
        "alcanza": stock_raciones >= nec["raciones"] and stock_agua >= nec["agua_litros"],
        # Días que dura el stock actual sin reserva.
        "dias_autonomia": min(stock_raciones // (personal * RACIONES_POR_DIA),
                              int(stock_agua // (personal * AGUA_LITROS_POR_DIA))),
    }


if __name__ == "__main__":
    r = revisar_stock(personal=40, dias=5, stock_raciones=600, stock_agua=700)
    print("Necesidades (con 10% de reserva):", r["raciones"], "raciones y", r["agua_litros"], "litros de agua")
    print("¿Alcanza el stock?", "sí" if r["alcanza"] else "no")
    print("Faltan:", r["faltan_raciones"], "raciones y", r["faltan_agua_litros"], "litros")
    print("Autonomía con el stock actual:", r["dias_autonomia"], "días")
