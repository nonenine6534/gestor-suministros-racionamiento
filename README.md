# Gestor de suministros y raciones

## Problema que resuelve
Calcular a ojo la comida y el agua de un ejercicio de varios días es la receta para quedarse corto el último día o cargar de más. Este gestor calcula las necesidades exactas según personal y días, añade una reserva de seguridad y comprueba si el stock disponible alcanza.

## Qué hace
- `necesidades(personal, dias, reserva_pct)`: raciones (3 por persona y día) y agua (3,5 litros por persona y día), con reserva porcentual configurable.
- `revisar_stock(...)`: cuánto falta de cada cosa si el stock no alcanza y cuántos días de autonomía da el stock actual.

## Cómo ejecutarlo
```bash
python3 main.py        # demo: 40 personas, 5 días, stock de 600 raciones y 700 L
python3 test_main.py   # 4 pruebas
```
Sin dependencias externas (solo biblioteca estándar de Python 3).

## Ejemplo de salida
```
Necesidades (con 10% de reserva): 660 raciones y 771 litros de agua
¿Alcanza el stock? no
Faltan: 60 raciones y 71 litros
Autonomía con el stock actual: 5 días
```

## Nota

Proyecto educativo de simulación/gestión de Carlos Destrades (nonenine6534), parte de su serie de repositorios de práctica. Sin instrucciones de armas ni datos reales sensibles; los datos de ejemplo son inventados.
