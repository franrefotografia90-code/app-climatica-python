# App climática Python

Proyecto grupal del **Proyecto I — AI 4 Inclusion**.

Aplicación de consola en Python para registrar, validar y consultar datos climáticos urbanos.

## Objetivo del MVP

La aplicación permitirá registrar observaciones climáticas con fecha, zona geográfica, temperatura (°C), humedad (%), viento (km/h) y lluvia (mm). También deberá consultar registros por zona y generar alertas de calor, viento y lluvia.

## Estructura inicial

```text
app-climatica-python/
├── main.py
├── validaciones.py
├── almacenamiento.py
├── consultas.py
├── alertas.py
├── data/
│   └── registros.json
├── tests/
├── requirements.txt
├── .gitignore
├── dailies.md
└── retrospectivas.md
```

Los módulos son un **esqueleto inicial**. El equipo debe acordar las interfaces y desarrollar las funcionalidades durante los sprints.

## Preparar el entorno

Requiere Python 3.10 o superior.

1. Clonar el repositorio:

   ```bash
   git clone https://github.com/franrefotografia90-code/app-climatica-python.git
   cd app-climatica-python
   ```

2. Crear y activar un entorno virtual:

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

3. Instalar dependencias:

   ```bash
   python -m pip install -r requirements.txt
   ```

## Ejecutar

```bash
python main.py
```

En esta fase solo se muestra un mensaje de inicio; las funcionalidades del MVP están pendientes.

## Ejecutar pruebas

Cuando el equipo incorpore las pruebas automatizadas:

```bash
pytest
```

## Trabajo en equipo

- Trabajar mediante ramas y Pull Requests hacia `main`.
- Revisar los cambios antes de fusionarlos.
- Mantener las tareas y bloqueos actualizados en el tablero.
- Registrar las reuniones en [dailies.md](dailies.md) y las retrospectivas en [retrospectivas.md](retrospectivas.md).
- No subir entornos virtuales, archivos temporales ni credenciales.

## Estado

**Inicialización del repositorio completada.** Pendiente: acordar contratos de funciones, repartir tareas del Sprint 1 e implementar el registro y guardado seguro de datos.
