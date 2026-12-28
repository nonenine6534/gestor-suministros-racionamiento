from main import necesidades, revisar_stock

def test_necesidades_sin_reserva():
    n = necesidades(10, 2, reserva_pct=0)
    assert n["raciones"] == 60 and n["agua_litros"] == 70

def test_reserva_aumenta():
    assert necesidades(10, 2, 10)["raciones"] > necesidades(10, 2, 0)["raciones"]

def test_stock_insuficiente():
    r = revisar_stock(40, 5, stock_raciones=100, stock_agua=100)
    assert not r["alcanza"] and r["faltan_raciones"] > 0

def test_autonomia():
    r = revisar_stock(10, 5, stock_raciones=300, stock_agua=350, reserva_pct=0)
    assert r["dias_autonomia"] == 10 and r["alcanza"]

if __name__ == "__main__":
    test_necesidades_sin_reserva(); test_reserva_aumenta()
    test_stock_insuficiente(); test_autonomia()
    print("4 pruebas OK")
