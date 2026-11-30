# Validaciones de datos climáticos

Este módulo centraliza las reglas de validación definidas en
`docs/contrato_interfaces.md`.

## Estructura del registro

El registro debe ser un diccionario con exactamente estas seis claves:
`fecha`, `zona`, `temperatura`, `humedad`, `viento` y `lluvia`.
Se rechazan tanto los campos obligatorios ausentes como las claves adicionales.

## Rangos admitidos

| Campo | Tipo admitido | Rango |
|---|---|---|
| Temperatura | `int` o `float` (no booleano) | -20 a 50 °C, ambos incluidos |
| Humedad | `int` o `float` (no booleano) | 0 a 100 %, ambos incluidos |
| Viento | `int` o `float` (no booleano) | 0 a 150 km/h, ambos incluidos |
| Lluvia | `int` o `float` (no booleano) | Mayor o igual a 0 mm |

Los valores deben ser numéricos y finitos. Se rechazan cadenas de texto,
entradas vacías, booleanos, `NaN` e infinitos. Se admiten números enteros y
decimales; durante la captura se acepta coma o punto como separador decimal.

## Validación y alertas

Los rangos anteriores son límites de validación de calidad de los datos.
Los umbrales de alerta son reglas distintas: un registro válido puede activar
una alerta sin ser rechazado. Por ejemplo, una temperatura de 48 °C está
dentro del rango admitido (-20 a 50 °C) y supera el umbral de calor (>40 °C),
por lo que debe poder registrarse y posteriormente generar la alerta
correspondiente.

Los valores fuera de los rangos de validación se rechazan, aunque sean
numéricos, de acuerdo con los requisitos del proyecto.

Las alertas meteorológicas usan umbrales independientes de esos límites:

| Alerta | Condición |
|---|---|
| Calor | Temperatura superior a 40 °C |
| Viento fuerte | Viento igual o superior a 80 km/h |
| Lluvia intensa | Acumulación diaria igual o superior a 20 mm |

La función `calcular_alertas` devuelve las alertas activas de viento y lluvia.
Por tanto, una lluvia de 20 mm activa la alerta aunque no se supere el umbral
de viento; una lluvia inferior a 20 mm no la activa.

## Interfaces

- `validar_fecha(fecha: str) -> tuple[bool, str]`
- `validar_zona(zona: str) -> tuple[bool, str]`
- `validar_registro(registro: dict) -> tuple[bool, str]`

`validar_registro` comprueba primero la estructura y las seis claves exactas,
después fecha y zona, y finalmente temperatura, humedad, viento y lluvia.
Devuelve únicamente el primer error y no modifica ni guarda el registro.

En el flujo de consola, `solicitar_registro()` valida el diccionario completo
antes de devolverlo. Si no supera la validación, se muestra el primer error y
se solicita de nuevo el conjunto de seis campos. De esta forma,
`registrar_datos()` solo recibe un registro válido y todavía no lo persiste.

## Ejecución de pruebas

Desde la raíz del repositorio:

```bash
python -m pytest -v
```

Las pruebas cubren los límites incluidos, valores fuera de rango, tipos
incorrectos, booleanos, valores no finitos, claves ausentes o adicionales,
primer error, reintento de captura y ausencia de modificaciones del registro.
