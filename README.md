# App climática Python

Proyecto grupal del **Proyecto I — AI 4 Inclusion**.

Aplicación de consola en Python para registrar, validar y consultar datos climáticos urbanos.

## Objetivo del MVP

La aplicación permitirá registrar observaciones climáticas con fecha, zona geográfica, temperatura (°C), humedad (%), viento (km/h) y lluvia (mm). También deberá consultar registros por zona y generar alertas de calor, viento y lluvia.

## Estructura del proyecto

```text
app-climatica-python/
├── src/
│   └── app_climatica/         # Código del paquete instalable
│       ├── __init__.py
│       ├── __main__.py
│       ├── cli.py             # Menú y coordinación de flujos
│       ├── validaciones.py    # Reglas de validación
│       ├── almacenamiento.py  # Persistencia JSON
│       ├── consultas.py       # Consultas
│       └── alertas.py         # Alertas
├── main.py                    # Lanzador compatible
├── data/
│   └── registros.json
├── tests/                     # Pruebas organizadas por módulo
├── docs/                      # Contratos y documentación
├── requirements.txt
├── .gitignore
├── dailies.md
└── retrospectivas.md
```

Los módulos están agrupados en el paquete `app_climatica` y mantienen
responsabilidades separadas. `main.py` en la raíz conserva el comando de
inicio existente; el paquete también se puede ejecutar directamente.

La interfaz de consola coordina los flujos y usa los módulos de validación y
almacenamiento. Las reglas de esos módulos se pueden probar sin iniciar el
menú. Las pruebas siguen agrupadas por área dentro de `tests/`.

## Preparar el entorno

Requiere Python 3.10 o superior.

1. Clonar el repositorio:

   ```bash
   git clone https://github.com/franrefotografia90-code/app-climatica-python.git
   cd app-climatica-python
   ```

2. Crear y activar el entorno de Python que usarás para el proyecto:

   **Windows (PowerShell):**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS / Linux:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Instalar el paquete en modo editable y las dependencias de desarrollo:

   ```bash
   python -m pip install -e .
   python -m pip install -r requirements.txt
   ```

## Ejecutar

```bash
python main.py
```

También puedes iniciar la aplicación como paquete:

```bash
python -m app_climatica
```

El menú permite capturar y validar registros climáticos y guardarlos en
`data/registros.json`. Antes de guardar, la aplicación carga los datos
existentes y evita duplicados por la combinación de fecha y zona (ignorando
mayúsculas/minúsculas y espacios exteriores en la zona). Los registros previos
se conservan.

Si el archivo no existe, el primer registro crea el almacenamiento. Si el JSON
existente está corrupto o tiene una estructura incorrecta, la aplicación
muestra un error y no lo sustituye por una lista vacía.

La consulta por zona está disponible en la opción 2 del menú. Al guardar un
registro, la aplicación muestra las alertas activadas por calor, viento o
lluvia intensa; si no se supera ningún umbral, informa que no hay alertas.

## Ejecutar pruebas

Para ejecutar la suite automatizada:

```bash
python -m pytest -v
```

Las pruebas de integración utilizan archivos temporales; no modifican
`data/registros.json`.

## Trabajo en equipo

- Trabajar mediante ramas y Pull Requests hacia `main`.
- Revisar los cambios antes de fusionarlos.
- Mantener las tareas y bloqueos actualizados en el tablero.
- Registrar las reuniones en [dailies.md](dailies.md) y las retrospectivas en [retrospectivas.md](retrospectivas.md).
- No subir entornos virtuales, archivos temporales ni credenciales.

## Estado

La estructura del paquete conserva el lanzador existente y permite añadir
funcionalidades manteniendo sus responsabilidades separadas.
