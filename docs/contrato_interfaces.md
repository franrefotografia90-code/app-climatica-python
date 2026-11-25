# Contrato de interfaces de funciones
## Proyecto I — App Climática Python

**Versión:** 1.0  
**Estado:** Validado por Roberto (Product Owner); pendiente de revisión/aceptación del equipo  
**Fase:** Sprint 0 — Preparación  
**Lenguaje:** Python  
**Persistencia:** JSON

---

## 1. Objetivo

Establecer los nombres, parámetros, tipos de datos, valores de retorno y responsabilidades de las funciones principales del proyecto. Todas las personas del equipo deberán respetar estas interfaces para facilitar el desarrollo paralelo y la integración de módulos.

## 2. Estructura común del registro

Todos los módulos utilizarán un diccionario Python con exactamente estas seis claves:

```python
registro = {
    "fecha": "2026-11-23",
    "zona": "Centro",
    "temperatura": 28.5,
    "humedad": 65,
    "viento": 15.0,
    "lluvia": 0.0
}
```

| Campo | Tipo | Unidad / formato |
|---|---|---|
| fecha | str | AAAA-MM-DD |
| zona | str | Nombre de zona |
| temperatura | int o float | °C |
| humedad | int o float | % |
| viento | int o float | km/h |
| lluvia | int o float | mm de acumulación diaria |

Los valores numéricos no podrán ser booleanos (`True` o `False`).

## 3. Módulo `validaciones.py`

Todas las funciones devolverán una tupla `(resultado, mensaje)`.

- `True`: dato válido.
- `False`: dato no válido.
- `mensaje`: explicación del resultado.

### Funciones

**`validar_fecha(fecha: str) -> tuple[bool, str]`**

Comprueba que la fecha tiene formato AAAA-MM-DD y corresponde a una fecha real del calendario.

**`validar_zona(zona: str) -> tuple[bool, str]`**

Comprueba que la zona es una cadena de texto no vacía y no contiene únicamente espacios.

**`validar_registro(registro: dict) -> tuple[bool, str]`**

Comprueba que:
- El registro es un diccionario.
- Contiene exactamente los seis campos acordados; rechaza campos ausentes y claves adicionales.
- Los tipos son correctos.
- Fecha y zona cumplen sus validaciones.
- Los valores numéricos respetan los rangos establecidos.
- Los valores numéricos son finitos y no booleanos.

### Rangos de validación

| Campo | Rango permitido |
|---|---|
| Temperatura | -20 a 50 °C |
| Humedad | 0 a 100 % |
| Viento | 0 a 150 km/h |
| Lluvia | Mayor o igual a 0 mm |

La validación devolverá únicamente el primer error encontrado, siguiendo un orden fijo de comprobación. Ejemplo:

```python
(False, "La humedad debe estar entre 0 y 100")
```

La validación no guardará ni modificará el registro.

**Distinción entre validación y alertas:** los rangos anteriores determinan si una medición es admisible para el registro. Los umbrales de alertas son independientes y se aplican posteriormente a registros válidos. Por ejemplo, 48 °C está dentro del rango de temperatura permitido y supera el umbral de alerta por calor (>40 °C): se registra y puede activar una alerta. Una medición fuera del rango de validación, como 80 °C o humedad del 110 %, se rechaza como posible dato incoherente.

## 4. Módulo `almacenamiento.py`

**Archivo de datos:** `data/registros.json`

**`cargar_registros(ruta: str) -> list[dict]`**
- Lee los registros existentes.
- Devuelve una lista de diccionarios.
- Si el archivo no existe, devuelve una lista vacía.
- Si el JSON está corrupto o su estructura no es válida, comunica el error mediante una excepción controlada.
- Nunca interpreta un archivo corrupto como una lista vacía.

**`guardar_registros(registros: list[dict], ruta: str) -> tuple[bool, str]`**
- Guarda la lista completa de registros.
- Mantiene los registros anteriores.
- Devuelve confirmación o mensaje de error.
- No debe sobrescribir datos si se produce un error de escritura.

**`existe_registro(registros: list[dict], fecha: str, zona: str) -> bool`**

Comprueba si existe la misma combinación de fecha y zona. La comparación de zonas ignorará diferencias entre mayúsculas y minúsculas y espacios exteriores.

- `True`: ya existe.
- `False`: no existe.

### Reglas de almacenamiento
1. Validar antes de guardar.
2. Comprobar duplicados antes de añadir.
3. No perder registros anteriores.
4. No sobrescribir silenciosamente un JSON corrupto.
5. Mantener el formato JSON legible.

## 5. Módulo `consultas.py`

**`consultar_por_zona(registros: list[dict], zona: str) -> list[dict]`**

Filtra los registros por zona, ignorando diferencias entre mayúsculas/minúsculas y espacios exteriores. Devuelve los registros coincidentes, una lista vacía si no hay resultados y no modifica la lista original.

## 6. Módulo `alertas.py`

**`calcular_alertas(registro: dict) -> list[str]`**

Analiza los valores del registro y devuelve una lista de mensajes para todas las alertas activadas. Si no hay ninguna, devuelve una lista vacía.

### Umbrales acordados para el MVP

| Situación | Condición |
|---|---|
| Calor | Temperatura superior a 40 °C |
| Viento fuerte | Viento igual o superior a 80 km/h |
| Lluvia intensa | Lluvia igual o superior a 20 mm diarios |

Ejemplo:

```python
[
    "ALERTA DE CALOR: temperatura superior a 40 °C",
    "ALERTA DE VIENTO: velocidad igual o superior a 80 km/h"
]
```

Estos umbrales son reglas internas del proyecto educativo y no sustituyen protocolos oficiales de emergencia.

## 7. Módulo `main.py`

**`mostrar_menu() -> str`**

Muestra las opciones y devuelve la opción seleccionada:
1. Registrar datos.
2. Consultar por zona.
3. Salir.

**`solicitar_registro() -> dict`**

Solicita los seis campos al usuario y construye el diccionario del registro.

**`ejecutar_menu() -> None`**

Gestiona el menú y coordina las llamadas a los demás módulos. No duplica la lógica de validación, consulta ni almacenamiento.

## 8. Flujo de registro de datos

1. `main.py` solicita los datos y construye el diccionario.
2. `validaciones.py` comprueba el registro.
3. Si no es válido, se informa del primer error y se permite corregirlo volviendo a solicitar los seis campos.
4. `almacenamiento.py` carga los registros existentes.
5. Se comprueba si existe la combinación fecha + zona.
6. Si no existe, se incorpora el registro y se guarda la lista completa.
7. Se informa del resultado.

## 9. Flujo de consulta

1. El usuario selecciona consultar por zona.
2. `main.py` solicita la zona.
3. `almacenamiento.py` carga los registros.
4. `consultas.py` filtra por zona.
5. `main.py` muestra los resultados.

## 10. Flujo de alertas

1. Se obtiene un registro válido.
2. `alertas.py` analiza temperatura, viento y lluvia.
3. Devuelve todas las alertas activadas.
4. `main.py` muestra los mensajes.

## 11. Reglas de integración

- No modificar unilateralmente nombres de funciones, parámetros ni retornos.
- Utilizar siempre la estructura de registro acordada.
- Cada módulo modifica únicamente datos bajo su responsabilidad.
- Comunicar errores de forma comprensible.
- Comunicar al equipo cualquier cambio propuesto en las interfaces antes de integrarlo.
- Integrar el código en `main` mediante Pull Request revisado por otra persona.

## 12. Criterio de aceptación del contrato

El contrato se considerará aceptado cuando:
- Todos los integrantes conozcan las interfaces.
- Los nombres y parámetros estén acordados.
- Los tipos de retorno estén definidos.
- Los umbrales de alertas estén acordados.
- Las responsabilidades de cada módulo estén claras.
- El documento esté integrado en el repositorio.

---

**Validación funcional del PO:** Roberto.  
**Versión:** 1.0.
