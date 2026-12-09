<div align="center">

![App Climática Python — Estación Climática Urbana](docs/assets/hero-estacion-climatica.svg)

<br/>

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-06b6d4?style=for-the-badge&logo=python&logoColor=white)](pyproject.toml)
[![Rich 15.0.0](https://img.shields.io/badge/UI-Rich%2015.0.0-38bdf8?style=for-the-badge&logo=windowsterminal&logoColor=white)](src/app_climatica/visual.py)
[![Plotext](https://img.shields.io/badge/Gr%C3%A1ficos-Plotext-0ea5e9?style=for-the-badge)](src/app_climatica/graficos.py)
[![Pytest](https://img.shields.io/badge/Tests-Pytest-10b981?style=for-the-badge&logo=pytest&logoColor=white)](tests/)
[![GitHub Actions CI](https://img.shields.io/badge/CI-GitHub%20Actions-9333ea?style=for-the-badge&logo=githubactions&logoColor=white)](.github/workflows/ci.yml)
[![AI 4 Inclusion](https://img.shields.io/badge/Proyecto%20I-AI%204%20Inclusion-f59e0b?style=for-the-badge)](docs/definition_of_done.md)

<br/>

### Navegación rápida del repositorio

[![Explorar código](https://img.shields.io/badge/Código_Fuente-src/app__climatica-0c162d?style=flat-square&logo=python&logoColor=white&labelColor=06b6d4)](src/app_climatica/)
[![Demo en consola](https://img.shields.io/badge/Demo_CLI-ver_animación-0c162d?style=flat-square&logo=windowsterminal&logoColor=white&labelColor=9333ea)](#◈-demo-en-consola)
[![Interfaz CLI](https://img.shields.io/badge/Menú_CLI-cli.py-0c162d?style=flat-square&logo=gnubash&logoColor=white&labelColor=38bdf8)](src/app_climatica/cli.py)
[![Validaciones](https://img.shields.io/badge/Validaciones-validaciones.py-0c162d?style=flat-square&logo=checkmarx&logoColor=white&labelColor=10b981)](src/app_climatica/validaciones.py)
[![Alertas](https://img.shields.io/badge/Alertas-alertas.py-0c162d?style=flat-square&logo=statuspage&logoColor=white&labelColor=e11d48)](src/app_climatica/alertas.py)
[![Consultas](https://img.shields.io/badge/Consultas-consultas.py-0c162d?style=flat-square&logo=elasticsearch&logoColor=white&labelColor=06b6d4)](src/app_climatica/consultas.py)
[![Estadísticas](https://img.shields.io/badge/Estadísticas-estadisticas.py-0c162d?style=flat-square&logo=plotly&logoColor=white&labelColor=0ea5e9)](src/app_climatica/estadisticas.py)
[![Gráficos](https://img.shields.io/badge/Gráficos-graficos.py-0c162d?style=flat-square&logo=chartdotjs&logoColor=white&labelColor=38bdf8)](src/app_climatica/graficos.py)
[![Almacenamiento](https://img.shields.io/badge/JSON_Seguro-almacenamiento.py-0c162d?style=flat-square&logo=json&logoColor=white&labelColor=10b981)](src/app_climatica/almacenamiento.py)
<br/>
[![Suite Tests](https://img.shields.io/badge/Tests-tests/-0c162d?style=flat-square&logo=pytest&logoColor=white&labelColor=10b981)](tests/)
[![Contratos Docs](https://img.shields.io/badge/Contratos-docs/-0c162d?style=flat-square&logo=readthedocs&logoColor=white&labelColor=9333ea)](docs/contrato_interfaces.md)
[![Dailies](https://img.shields.io/badge/Dailies-dailies.md-0c162d?style=flat-square&logo=markdown&logoColor=white&labelColor=f59e0b)](dailies.md)
[![Retrospectivas](https://img.shields.io/badge/Retrospectivas-retrospectivas.md-0c162d?style=flat-square&logo=markdown&logoColor=white&labelColor=f59e0b)](retrospectivas.md)

</div>

---

<details open>
<summary><strong>Índice</strong></summary>

- [Descripción del proyecto](#-descripción-del-proyecto)
- [Demo en consola](#-demo-en-consola)
- [Flujo de la aplicación](#-flujo-de-la-aplicación)
- [Arquitectura y mapa del proyecto](#-arquitectura-y-mapa-del-proyecto)
- [Reglas de validación y umbrales de alertas](#-reglas-de-validación-y-umbrales-de-alertas)
- [Instalación y puesta en marcha](#-instalación-y-puesta-en-marcha)
- [Comandos rápidos](#-comandos-rápidos)
- [Uso de la aplicación](#-uso-de-la-aplicación)
- [Pruebas automatizadas e Integración Continua](#-pruebas-automatizadas-e-integración-continua)
- [Estado de los módulos](#-estado-de-los-módulos)
- [Hoja de ruta](#-hoja-de-ruta)
- [Trabajo en equipo y documentación](#-trabajo-en-equipo-y-documentación)
- [Herramientas de desarrollo](#-herramientas-de-desarrollo)
- [Créditos y equipo](#-créditos-y-equipo)

</details>

---

## ◈ Descripción del proyecto

**App Climática Python** es una estación meteorológica urbana en consola desarrollada en equipo para el **Proyecto I — AI 4 Inclusion**. Combina una interfaz visual en terminal con **Rich** y gráficos cronológicos con **Plotext** para registrar, validar, almacenar y analizar observaciones climáticas de forma segura.

- [x] **Captura y validación estricta:** verifica fechas reales, zonas y rangos físicos antes de guardar.
- [x] **Persistencia segura:** almacena el histórico en JSON evitando duplicados (`fecha + zona`) y protegiendo ante archivos corruptos.
- [x] **Motor de alertas y emergencias:** detecta calor extremo, viento fuerte y lluvia intensa al instante y permite consultar emergencias activas de hoy y ayer.
- [x] **Analítica en terminal:** genera informes estadísticos de los últimos 30 días y cuatro gráficos de evolución con **Plotext**.

<details>
<summary><strong>📄 Ver ejemplo de registro en <code>data/registros.json</code></strong></summary>

```json
{
  "fecha": "2026-12-09",
  "zona": "Centro",
  "temperatura": 41.5,
  "humedad": 22,
  "viento": 85,
  "lluvia": 0.0
}
```

</details>

```diff
+ [OK] Registro validado y guardado en data/registros.json
! [ALERTA CALOR]  Temperatura > 40 °C (41.5 °C)
! [ALERTA VIENTO] Viento >= 80 km/h (85 km/h)
```

<div align="center">

![Panel Rich CLI y Motor de Alertas](docs/assets/panel-alertas-climaticas.svg)

</div>

---

## ◈ Demo en consola

Demostración paso a paso de una sesión real ejecutando `python -m app_climatica`: inicio, registro validado, control de duplicados, consultas, emergencias activas, informe estadístico y salida.

<div align="center">

![Demo interactiva en consola de App Climática Python](docs/assets/demo-consola.gif)

<sub>Flujo mostrado: inicio CLI → opción 1 (registro + validación + alertas) → duplicado bloqueado → opción 2 (consulta por zona) → opción 3 (emergencias activas) → opción 4 (informe y gráficos Plotext) → opción 5 (salida).</sub>

</div>

---

## ◈ Flujo de la aplicación

Diagrama sencillo del recorrido que sigue cada medición desde la consola hasta el almacenamiento y las alertas:

```mermaid
flowchart LR
    A["🚀 Inicio<br/>main.py / -m app_climatica"] --> B["🖥️ Menú CLI<br/>cli.py + visual.py"]
    B -->|Opción 1: Registrar| C["🛡️ Validación<br/>validaciones.py"]
    C --> D["💾 Persistencia JSON<br/>almacenamiento.py"]
    D --> E["📦 Histórico<br/>data/registros.json"]
    D --> F["🚨 Motor de Alertas<br/>alertas.py"]
    B -->|Opción 2: Consultar| G["🔎 Filtro por Zona<br/>consultas.py"]
    B -->|Opción 3: Emergencias| F
    B -->|Opción 4: Informe| I["📊 Estadísticas y Gráficos<br/>estadisticas.py + graficos.py (Plotext)"]
    E --> G
    E --> F
    E --> I
    B -.-> H["📝 Trazabilidad<br/>logging_config.py → logs/app.log"]

    classDef entry fill:#0c162d,stroke:#06b6d4,stroke-width:2px,color:#e2e8f0
    classDef menu fill:#111c33,stroke:#38bdf8,stroke-width:2px,color:#e2e8f0
    classDef safe fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#ecfdf5
    classDef alert fill:#4c0519,stroke:#f43f5e,stroke-width:2px,color:#ffe4e6
    classDef stats fill:#2e1065,stroke:#a855f7,stroke-width:2px,color:#f3e8ff
    classDef log fill:#1e293b,stroke:#94a3b8,stroke-dasharray: 4 4,color:#cbd5e1

    class A entry
    class B menu
    class C,D,E,G safe
    class F alert
    class I stats
    class H log
```

---

## ◈ Arquitectura y mapa del proyecto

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
├─ 📦 requirements.txt               # pytest + rich==15.0.0 + plotext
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

## ◈ Reglas de validación y umbrales de alertas

<div align="center">

![Panel Rich CLI y Motor de Alertas](docs/assets/panel-alertas-climaticas.svg)

</div>

| Variable | Rango válido ([`validaciones.py`](src/app_climatica/validaciones.py)) | Umbral de alerta ([`alertas.py`](src/app_climatica/alertas.py)) |
| :--- | :--- | :--- |
| **Fecha** | Formato exacto `AAAA-MM-DD` y fecha real de calendario | — |
| **Zona** | Cadena de texto no vacía (normalizada al comparar duplicados) | — |
| **Temperatura** | `-20` a `50 °C` | ![Calor > 40 °C](https://img.shields.io/badge/Calor-%3E%2040%20%C2%B0C-e11d48?style=flat-square) |
| **Humedad** | `0` a `100 %` | — |
| **Viento** | `0` a `150 km/h` | ![Viento >= 80 km/h](https://img.shields.io/badge/Viento-%3E%3D%2080%20km%2Fh-f59e0b?style=flat-square) |
| **Lluvia** | `>= 0 mm` | ![Lluvia >= 20 mm](https://img.shields.io/badge/Lluvia-%3E%3D%2020%20mm-0ea5e9?style=flat-square) |

> [!IMPORTANT]
> La combinación **fecha + zona** actúa como clave única: si intentas registrar el mismo día y zona (ignorando mayúsculas o espacios sobrantes), la app bloquea el duplicado.

### Cómo evalúa las alertas (`alertas.py`)

Cada registro validado pasa por [`calcular_alertas`](src/app_climatica/alertas.py), que comprueba de forma independiente los tres umbrales y devuelve la lista de avisos activados:

```python
def calcular_alertas(registro: dict) -> list[str]:
    alertas = []
    if registro["temperatura"] > UMBRAL_CALOR_C:        # > 40 °C
        alertas.append("ALERTA DE CALOR: temperatura superior a 40 °C")
    if registro["viento"] >= UMBRAL_VIENTO_FUERTE_KMH:  # >= 80 km/h
        alertas.append("ALERTA DE VIENTO: velocidad igual o superior a 80 km/h")
    if registro["lluvia"] >= UMBRAL_LLUVIA_INTENSA_MM:  # >= 20 mm
        alertas.append("ALERTA DE LLUVIA: precipitación igual o superior a 20 mm diarios")
    return alertas
```

---

## ◈ Instalación y puesta en marcha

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

## ◈ Comandos rápidos

| Acción | Comando |
| :--- | :--- |
| Iniciar la app | `python main.py` · `python -m app_climatica` |
| Ejecutar todos los tests | `python -m pytest -v` |
| Ejecutar un test concreto | `python -m pytest tests/test_alertas.py -v` |
| Ver el log en vivo (PowerShell) | `Get-Content logs/app.log -Wait` |
| Ver el log en vivo (macOS / Linux) | `tail -f logs/app.log` |
| Salir del menú | opción <kbd>5</kbd> · forzar con <kbd>Ctrl</kbd> + <kbd>C</kbd> |

---

## ◈ Uso de la aplicación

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
- **Opción `4` · Informe estadístico y gráficos por zona:** solicita una zona y genera un informe de los últimos 30 días naturales junto con cuatro gráficos de líneas en terminal con **Plotext** (temperatura, humedad, viento y precipitaciones). Solo utiliza observaciones existentes (sin rellenar días sin datos ni modificar el JSON).
- **Opción `5` · Salir:** cierra la sesión de forma limpia.

> [!TIP]
> Si [`data/registros.json`](data/registros.json) no existe, se crea automáticamente con el primer registro. Si está corrupto o mal estructurado, la app muestra el error, lo registra en `logs/app.log` y **nunca** sobrescribe tus datos con una lista vacía.

La consulta de emergencias y el informe estadístico se representan directamente en la terminal mediante tablas Rich y gráficos Plotext.

---

## ◈ Pruebas automatizadas e Integración Continua

Ejecuta toda la suite con:

```bash
python -m pytest -v
```

- Las pruebas en [`tests/`](tests/) cubren validaciones de fechas/zonas/mediciones, almacenamiento seguro, logging, integridad del histórico versionado, detección de duplicados, consultas por zona, alertas, estadísticas y flujos de menú.
- Las pruebas de integración usan rutas temporales y **no modifican** [`data/registros.json`](data/registros.json). Una prueba específica comprueba que el histórico versionado se puede cargar, validar y leer sin duplicados.
- Cada `push` y `pull_request` hacia `main` ejecuta automáticamente el flujo [`ci.yml`](.github/workflows/ci.yml) en Python `3.10` y `3.12`.

---

## ◈ Estado de los módulos

| Módulo | Función | Estado |
| :--- | :--- | :---: |
| `validaciones.py` | Fecha, zona y rangos | ![estable](https://img.shields.io/badge/estable-10b981?style=flat-square) |
| `almacenamiento.py` | JSON seguro y duplicados | ![estable](https://img.shields.io/badge/estable-10b981?style=flat-square) |
| `consultas.py` | Filtro por zona | ![estable](https://img.shields.io/badge/estable-10b981?style=flat-square) |
| `alertas.py` | Calor, viento y lluvia | ![estable](https://img.shields.io/badge/estable-10b981?style=flat-square) |
| `estadisticas.py` · `graficos.py` | Informe 30 días y Plotext | ![nuevo](https://img.shields.io/badge/nuevo-a855f7?style=flat-square) |
| `cli.py` · `visual.py` | Menú e interfaz Rich | ![estable](https://img.shields.io/badge/estable-10b981?style=flat-square) |
| `logging_config.py` | Logs de consola y `logs/app.log`, sin handlers duplicados | ![estable](https://img.shields.io/badge/estable-10b981?style=flat-square) |

---

## ◈ Hoja de ruta

- [x] Registro con validación estricta y control de duplicados
- [x] Motor de alertas y consulta de emergencias activas
- [x] Informe estadístico y gráficos Plotext
- [x] CI con GitHub Actions (Python 3.10 y 3.12)
- [ ] Exportar informes a CSV
- [ ] Comparativa entre zonas
- [ ] Importar datos de una API meteorológica abierta

> [!NOTE]
> Las casillas sin marcar son propuestas abiertas para futuras iteraciones del equipo.

---

## ◈ Trabajo en equipo y documentación

- Trabajar mediante ramas y Pull Requests revisados hacia `main`.
- Consultar los acuerdos técnicos en [`docs/contrato_interfaces.md`](docs/contrato_interfaces.md), [`docs/validaciones.md`](docs/validaciones.md), [`docs/definition_of_done.md`](docs/definition_of_done.md) y el informe de [`validación final`](docs/validacion_final.md).
- Registrar el seguimiento en [`dailies.md`](dailies.md) y [`retrospectivas.md`](retrospectivas.md).
- No subir entornos virtuales (`.venv`), logs locales ni credenciales.

---

## ◈ Herramientas de desarrollo

<details>
<summary><strong>Cómo se preparó la documentación visual</strong></summary>

<br/>

| Herramienta | Uso en el proyecto |
| :--- | :--- |
| **Python 3.10+** · **Rich** · **Plotext** | Aplicación, interfaz de consola y gráficos |
| **Pytest** · **GitHub Actions** | Pruebas y CI |
| **Pillow** | Generación de la demo animada y las capturas de `docs/assets/` |
| **Antigravity** + plugin `concilio-k4l1-anuu` | Renovación del README, diagramas Mermaid y assets visuales |
| **Shields.io** · **Simple Icons** | Badges e iconos vectoriales |

<sub>Documentación visual · sello <code>K4L1 &amp; A. Anu</code></sub>

</details>

---

## ◈ Créditos y equipo

Proyecto desarrollado de forma colaborativa dentro de **Proyecto I — AI 4 Inclusion**:

| Colaborador | Perfil GitHub |
| :--- | :--- |
| **franrefotografia90-code** | [@franrefotografia90-code](https://github.com/franrefotografia90-code) |
| **vio-jpg** | [@vio-jpg](https://github.com/vio-jpg) |
| **SebastianGironArcila** | [@SebastianGironArcila](https://github.com/SebastianGironArcila) |
| **K4L189 · K4L1** | [@K4L189](https://github.com/K4L189) |
| **florescamposmariajesus-bit** | [@florescamposmariajesus-bit](https://github.com/florescamposmariajesus-bit) |

> [!TIP]
> Gracias a todo el equipo por el trabajo conjunto en arquitectura, validaciones, pruebas automatizadas, interfaz Rich y analítica Plotext.

