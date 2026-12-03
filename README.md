<div align="center">

![App Climática Python — Estación Climática Urbana](docs/assets/hero-estacion-climatica.svg)

<br/>

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-06b6d4?style=for-the-badge&logo=python&logoColor=white)](pyproject.toml)
[![Rich 15.0.0](https://img.shields.io/badge/UI-Rich%2015.0.0-38bdf8?style=for-the-badge&logo=windowsterminal&logoColor=white)](src/app_climatica/visual.py)
[![Pytest](https://img.shields.io/badge/Tests-Pytest-10b981?style=for-the-badge&logo=pytest&logoColor=white)](tests/)
[![GitHub Actions CI](https://img.shields.io/badge/CI-GitHub%20Actions-9333ea?style=for-the-badge&logo=githubactions&logoColor=white)](.github/workflows/ci.yml)
[![AI 4 Inclusion](https://img.shields.io/badge/Proyecto%20I-AI%204%20Inclusion-f59e0b?style=for-the-badge)](docs/definition_of_done.md)

<br/>

### Navegación rápida del repositorio

[![Explorar código](https://img.shields.io/badge/📂_Código_Fuente-src/app__climatica-0c162d?style=flat-square&labelColor=06b6d4)](src/app_climatica/)
[![Demo en consola](https://img.shields.io/badge/🎬_Demo_CLI-ver_animación-0c162d?style=flat-square&labelColor=9333ea)](#-demo-en-consola)
[![Interfaz CLI](https://img.shields.io/badge/🖥️_Menú_CLI-cli.py-0c162d?style=flat-square&labelColor=38bdf8)](src/app_climatica/cli.py)
[![Validaciones](https://img.shields.io/badge/🛡️_Validaciones-validaciones.py-0c162d?style=flat-square&labelColor=10b981)](src/app_climatica/validaciones.py)
[![Alertas](https://img.shields.io/badge/🚨_Alertas-alertas.py-0c162d?style=flat-square&labelColor=e11d48)](src/app_climatica/alertas.py)
[![Consultas](https://img.shields.io/badge/🔎_Consultas-consultas.py-0c162d?style=flat-square&labelColor=06b6d4)](src/app_climatica/consultas.py)
[![Almacenamiento](https://img.shields.io/badge/💾_JSON_Seguro-almacenamiento.py-0c162d?style=flat-square&labelColor=10b981)](src/app_climatica/almacenamiento.py)
<br/>
[![Suite Tests](https://img.shields.io/badge/🧪_Tests-tests/-0c162d?style=flat-square&labelColor=10b981)](tests/)
[![Contratos Docs](https://img.shields.io/badge/📘_Contratos-docs/-0c162d?style=flat-square&labelColor=9333ea)](docs/contrato_interfaces.md)
[![Dailies](https://img.shields.io/badge/🗓️_Dailies-dailies.md-0c162d?style=flat-square&labelColor=f59e0b)](dailies.md)
[![Retrospectivas](https://img.shields.io/badge/🔄_Retrospectivas-retrospectivas.md-0c162d?style=flat-square&labelColor=f59e0b)](retrospectivas.md)

</div>

---

## ⛅ Descripción del proyecto

**App Climática Python** es una aplicación interactiva de consola desarrollada en equipo para el **Proyecto I — AI 4 Inclusion**. Permite capturar, validar, almacenar y consultar observaciones meteorológicas urbanas desde una interfaz visual con **Rich**, detectando automáticamente duplicados y activando alertas por calor extremo, viento fuerte y lluvia intensa.

<div align="center">

![Panel Rich CLI y Motor de Alertas](docs/assets/panel-alertas-climaticas.svg)

</div>

---

## 🎬 Demo en consola

Simulación paso a paso de una sesión real ejecutando `python -m app_climatica`: alta de un registro válido con activación de alertas, consulta filtrada por zona y salida limpia.

<div align="center">

![Demo interactiva en consola de App Climática Python](docs/assets/demo-consola.gif)

<sub>Flujo mostrado: inicio CLI → opción 1 (registro + validación + alertas) → opción 2 (consulta por zona) → opción 3 (salida).</sub>

</div>

---

## 🔀 Flujo de la aplicación

Diagrama sencillo del recorrido que sigue cada medición desde la consola hasta el almacenamiento y las alertas:

```mermaid
flowchart LR
    A["🚀 Inicio<br/>main.py / -m app_climatica"] --> B["🖥️ Menú CLI<br/>cli.py + visual.py"]
    B -->|Opción 1: Registrar| C["🛡️ Validación<br/>validaciones.py"]
    C --> D["💾 Persistencia JSON<br/>almacenamiento.py"]
    D --> E["📦 Histórico<br/>data/registros.json"]
    D --> F["🚨 Motor de Alertas<br/>alertas.py"]
    B -->|Opción 2: Consultar| G["🔎 Filtro por Zona<br/>consultas.py"]
    E --> G
    B -.-> H["📝 Trazabilidad<br/>logging_config.py → logs/app.log"]
```

---

## 🗺️ Arquitectura y mapa del proyecto

En lugar de un árbol plano, aquí tienes el mapa navegable por capas con acceso directo a cada archivo del código:

| Capa | Módulo / Ruta | Responsabilidad principal |
| :--- | :--- | :--- |
| 🚀 **Entrada** | [`main.py`](main.py) · [`__main__.py`](src/app_climatica/__main__.py) | Lanzador compatible (`python main.py` y `python -m app_climatica`). |
| 🖥️ **Interfaz & Flujo** | [`src/app_climatica/cli.py`](src/app_climatica/cli.py) | Coordina el menú (`1. Registrar`, `2. Consultar por zona`, `3. Emergencias activas`, `4. Informe estadístico`, `5. Salir`) y los flujos de usuario. |
| 🎨 **Presentación** | [`src/app_climatica/visual.py`](src/app_climatica/visual.py) | Paneles y tablas con **Rich**, gráficos de líneas en terminal con **Plotext**. |
| 🛡️ **Validación** | [`src/app_climatica/validaciones.py`](src/app_climatica/validaciones.py) | Verifica fechas reales (`AAAA-MM-DD`), zona no vacía y rangos climáticos válidos. |
| 💾 **Persistencia** | [`src/app_climatica/almacenamiento.py`](src/app_climatica/almacenamiento.py) | Carga/guarda [`data/registros.json`](data/registros.json), evita duplicados y protege ante JSON corruptos. |
| 🔎 **Consultas** | [`src/app_climatica/consultas.py`](src/app_climatica/consultas.py) | Filtra registros por zona ignorando mayúsculas/minúsculas y espacios exteriores. |
| 📊 **Estadísticas** | [`src/app_climatica/estadisticas.py`](src/app_climatica/estadisticas.py) · [`src/app_climatica/graficos.py`](src/app_climatica/graficos.py) | Calcula indicadores de los últimos 30 días y prepara gráficos cronológicos en terminal. |
| 🚨 **Alertas** | [`src/app_climatica/alertas.py`](src/app_climatica/alertas.py) | Evalúa umbrales de calor, viento fuerte y lluvia intensa sobre registros válidos. |
| 📝 **Logging** | [`src/app_climatica/logging_config.py`](src/app_climatica/logging_config.py) | Registra eventos y errores en `logs/app.log` y en la salida de consola. |
| 🧪 **Pruebas & CI** | [`tests/`](tests/) · [`ci.yml`](.github/workflows/ci.yml) | Suite automatizada con `pytest` ejecutada en GitHub Actions (Python `3.10` y `3.12`). |
| 📘 **Documentación** | [`docs/`](docs/) · [`dailies.md`](dailies.md) · [`retrospectivas.md`](retrospectivas.md) | Contratos de interfaces, reglas de validación, Definition of Done y seguimiento Scrum. |

<details>
<summary><strong>📂 Ver vista compacta de directorios</strong></summary>

```text
app-climatica-python/
├─ 🚀 main.py                        # Lanzador raíz compatible
├─ ⚙️ pyproject.toml                 # Configuración de paquete y pytest
├─ 📦 requirements.txt               # pytest + rich==15.0.0
├─ 🔁 .github/workflows/ci.yml       # Integración continua (Python 3.10 y 3.12)
├─ 📁 src/app_climatica/             # Código fuente del paquete
│   ├─ __init__.py · __main__.py
│   ├─ cli.py · visual.py            # Flujo principal e interfaz Rich
│   ├─ validaciones.py               # Reglas de fecha, zona y mediciones
│   ├─ almacenamiento.py             # Persistencia segura en JSON
│   ├─ consultas.py · alertas.py     # Búsqueda por zona y motor de alertas
│   ├─ estadisticas.py · graficos.py # Informe estadístico y gráficos de terminal
│   └─ logging_config.py             # Logging a logs/app.log
├─ 💾 data/                          # Histórico (registros.json) y esquema
├─ 🧪 tests/                         # Pruebas unitarias y de integración
└─ 📘 docs/                          # Contratos, DoD, validaciones y assets SVG
```

</details>

---

## 🛡️ Reglas de validación y 🚨 Umbrales de alertas

| Variable | Rango válido ([`validaciones.py`](src/app_climatica/validaciones.py)) | Umbral de alerta ([`alertas.py`](src/app_climatica/alertas.py)) |
| :--- | :--- | :--- |
| **Fecha** | Formato exacto `AAAA-MM-DD` y fecha real de calendario | — |
| **Zona** | Cadena de texto no vacía (normalizada al comparar duplicados) | — |
| **Temperatura** | `-20` a `50 °C` | **Alerta de calor:** `> 40 °C` |
| **Humedad** | `0` a `100 %` | — |
| **Viento** | `0` a `150 km/h` | **Alerta de viento:** `>= 80 km/h` |
| **Lluvia** | `>= 0 mm` | **Alerta de lluvia:** `>= 20 mm` diarios |

> [!NOTE]
> Los umbrales de alertas son reglas internas del proyecto educativo y no sustituyen protocolos meteorológicos oficiales.

---

## 🚀 Instalación y puesta en marcha

Requiere **Python 3.10 o superior**.

### 1. Clonar el repositorio

```bash
git clone https://github.com/franrefotografia90-code/app-climatica-python.git
cd app-climatica-python
```

### 2. Crear y activar el entorno virtual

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

### 3. Instalar el paquete y dependencias

```bash
python -m pip install -e .
python -m pip install -r requirements.txt
```

---

## 🖥️ Uso de la aplicación

Puedes iniciar la estación climática de cualquiera de estas dos formas:

```bash
python main.py
```

```bash
python -m app_climatica
```

- **Opción `1` · Registrar datos climáticos:** solicita los 6 campos, valida rangos y formato, impide duplicados por combinación de fecha + zona, guarda en [`data/registros.json`](data/registros.json) sin borrar el histórico y muestra la ficha junto con las alertas activadas.
- **Opción `2` · Consultar registros por zona:** filtra el histórico por zona (sin distinguir mayúsculas ni espacios sobrantes) y presenta los resultados en tabla Rich.
- **Opción `3` · Consultar emergencias activas:** muestra, para hoy y el día natural anterior, los registros que activan una o varias alertas existentes. La consulta es de solo lectura y no sustituye los avisos oficiales.
- **Opción `4` · Informe estadístico y gráficos por zona:** solicita una zona y muestra cuatro gráficos de evolución (temperatura, humedad, viento y precipitaciones) junto con un informe estadístico de los últimos 30 días naturales. Los gráficos son líneas reales dibujadas con Plotext, con ejes, fechas, marcadores y valores. Plotext está declarada en las dependencias del proyecto. Solo utiliza observaciones existentes, no completa días sin datos y no modifica el JSON.
- **Opción `5` · Salir:** cierra la sesión de forma limpia.

> [!TIP]
> Si [`data/registros.json`](data/registros.json) no existe, se crea automáticamente con el primer registro. Si está corrupto o mal estructurado, la app muestra el error, lo registra en `logs/app.log` y **nunca** sobrescribe tus datos con una lista vacía.

---

## 🧪 Pruebas automatizadas e Integración Continua

Ejecuta toda la suite con:

```bash
python -m pytest -v
```

- Las pruebas en [`tests/`](tests/) cubren validaciones de fechas/zonas/mediciones, almacenamiento seguro, detección de duplicados, consultas por zona, cálculo de alertas y flujos de menú.
- Las pruebas de integración usan rutas temporales y **no modifican** [`data/registros.json`](data/registros.json).
- Cada `push` y `pull_request` hacia `main` ejecuta automáticamente el flujo [`ci.yml`](.github/workflows/ci.yml) en Python `3.10` y `3.12`.

---

## 🤝 Trabajo en equipo y documentación

- Trabajar mediante ramas y Pull Requests revisados hacia `main`.
- Consultar los acuerdos técnicos en [`docs/contrato_interfaces.md`](docs/contrato_interfaces.md), [`docs/validaciones.md`](docs/validaciones.md) y [`docs/definition_of_done.md`](docs/definition_of_done.md).
- Registrar el seguimiento en [`dailies.md`](dailies.md) y [`retrospectivas.md`](retrospectivas.md).
- No subir entornos virtuales (`.venv`), logs locales ni credenciales.

### 👥 Contributors `4`

| <a href="https://github.com/franrefotografia90-code"><img src="https://github.com/franrefotografia90-code.png?size=96" width="56" alt="franrefotografia90-code"/><br/><sub><b>franrefotografia90-code</b></sub></a> | <a href="https://github.com/vio-jpg"><img src="https://github.com/vio-jpg.png?size=96" width="56" alt="vio-jpg"/><br/><sub><b>vio-jpg</b></sub></a> | <a href="https://github.com/SebastianGironArcila"><img src="https://github.com/SebastianGironArcila.png?size=96" width="56" alt="SebastianGironArcila"/><br/><sub><b>SebastianGironArcila</b></sub></a> | <a href="https://github.com/K4L189"><img src="https://github.com/K4L189.png?size=96" width="56" alt="K4L189"/><br/><sub><b>K4L189 · K4L1</b></sub></a> |
| :---: | :---: | :---: | :---: |


