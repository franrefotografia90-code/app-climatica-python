# Validaciones de datos climáticos

Este módulo centraliza las reglas de validación definidas en
`docs/contrato_interfaces.md`.

## Rangos admitidos

| Campo | Tipo admitido | Rango |
|---|---|---|
| Temperatura | `int` o `float` (no booleano) | -20 a 50 °C, ambos incluidos |
| Humedad | `int` o `float` (no booleano) | 0 a 100 %, ambos incluidos |
| Viento | `int` o `float` (no booleano) | 0 a 150 km/h, ambos incluidos |
| Lluvia | `int` o `float` (no booleano) | Mayor o igual a 0 mm |

Los valores deben ser numéricos y finitos. Se rechazan cadenas de texto,
entradas vacías, booleanos, `NaN` e infinitos.

## Interfaces

- `validar_fecha(fecha: str) -> tuple[bool, str]`
- `validar_zona(zona: str) -> tuple[bool, str]`
- `validar_registro(registro: dict) -> tuple[bool, str]`

`validar_registro` comprueba primero la estructura y los campos obligatorios,
después fecha y zona, y finalmente temperatura, humedad, viento y lluvia.
Devuelve únicamente el primer error y no modifica ni guarda el registro.

## Ejecución de pruebas

Desde la raíz del repositorio:

```bash
python -m pytest -v
```

Las pruebas cubren los límites incluidos, valores fuera de rango, tipos
incorrectos, booleanos, valores no finitos, campos ausentes, primer error y
ausencia de modificaciones del registro.
