# Seguimiento de dailies

## Seguimiento diario: 23 de noviembre–1 de diciembre de 2026

> Este seguimiento resume los avances del equipo a partir del historial de Git, los Pull Requests, GitHub Projects y la memoria de desarrollo. Las prioridades para continuar reflejan la secuencia de tareas del tablero.

### Integrantes y asignaciones visibles

En el repositorio y el tablero aparecen Sebastian Giron Arcila (`SebastianGironArcila`), `franrefotografia90-code`, `vio-jpg`, `K4L189` y `florescamposmariajesus-bit`/MariaJesus. Las tareas tienen asignados los roles Scrum de PO, SM y Desarrollo A/B/C. Cuando el historial permite identificar a la persona autora de un cambio, se indica en el avance correspondiente.

## 23 de noviembre — Inicio del repositorio y menú

- **Avances:** preparamos la estructura del proyecto, los módulos, el archivo JSON, las carpetas de pruebas y las plantillas de seguimiento. También quedó implementado el menú principal con sus primeras pruebas (PR #44).
- **Para continuar:** completar la captura de los seis campos del registro.
- **Bloqueos:** no aparecen bloqueos en el seguimiento del proyecto.
- **Estado del sprint:** menú principal y estructura inicial disponibles en el repositorio.

## 24 de noviembre — Captura del registro

- **Avances:** Sebastian Giron Arcila trabajó en la captura de datos y el PR #46 integró el flujo de registro. También incorporamos el contrato de interfaces y la Definition of Done.
- **Para continuar:** validar fecha, zona y mediciones antes de guardar.
- **Bloqueos:** no se registraron bloqueos.
- **Estado del sprint:** el menú ya solicitaba los datos climáticos; la validación completa y la persistencia seguían pendientes.

## 25 de noviembre — Validaciones, pruebas y CI

- **Avances:** añadimos validaciones de fecha y zona (PR #51), rangos para las mediciones y la estructura del registro (PR #52 y PR #54), organizamos las pruebas (PR #53) y configuramos CI (PR #50).
- **Para continuar:** integrar la lectura y escritura JSON con el registro validado y evitar duplicados.
- **Bloqueos:** se probó un revisor local con Ollama y se revirtió al día siguiente (PR #55 y PR #58). El historial no indica que afectara el trabajo principal.
- **Estado del sprint:** validaciones y CI integradas.

## 26 de noviembre — Persistencia y duplicados

- **Avances:** integramos la lectura segura del JSON, la conservación de registros previos, el manejo de errores y la detección de duplicados por fecha y zona (PR #56, #57 y #62). También reorganizamos la aplicación como paquete.
- **Para continuar:** añadir la consulta por zona y mejorar la presentación de la terminal.
- **Bloqueos:** el JSON corrupto o con estructura incorrecta se maneja como error y no sustituye los datos existentes. No se registraron otros bloqueos.
- **Estado del sprint:** el PR #62 informa de 89 pruebas superadas en Python 3.10 y 3.12.

## 27 de noviembre — Consulta por zona e interfaz Rich

- **Avances:** integramos la consulta por zona, la tabla Rich y ajustes de compatibilidad con las entradas del menú (PR #63). También se comprobó manualmente la consulta de registros de Madrid.
- **Para continuar:** completar las alertas meteorológicas previstas para el Sprint 2.
- **Bloqueos:** resolvimos la incompatibilidad entre la captura de entradas de Rich y las pruebas que sustituyen `input()`.
- **Estado del sprint:** PR #63 fusionado; sus comprobaciones registraron 98 pruebas superadas en Python 3.10 y 3.12.

## 28–29 de noviembre — Fin de semana

- **Avances:** no aparecen nuevos commits de desarrollo.
- **Para continuar:** retomar el Sprint 2 con las alertas de viento, calor y lluvia.
- **Bloqueos:** no se registraron.
- **Estado del sprint:** sin cambios nuevos en el repositorio.

## 30 de noviembre — Alertas e integración en el menú

- **Avances:** integramos las alertas de viento, calor y lluvia (PR #65, #66 y #67) y el flujo de alertas y consultas en el menú (PR #68). Sebastian Giron Arcila figura como autor de cambios de lluvia e integración.
- **Para continuar:** ampliar las pruebas automáticas y abordar logs y manejo robusto de errores (tarjetas S2-07 y S2-08).
- **Bloqueos:** no se registraron bloqueos para integrar las alertas.
- **Estado del sprint:** S2-05 y S2-06 completadas; S2-07 y S2-08 en curso.

## 1 de diciembre — Pruebas automáticas de validación y alertas

- **Avances:** añadimos cuatro pruebas que conectan validación y alertas. Ejecutamos la suite completa en `mi_env`: 120 pruebas superadas. Creamos la rama `feature/s2-07-tests` y abrimos el PR #69 para la tarjeta S2-07.
- **Para continuar:** solicitar la revisión del PR y avanzar con S2-08, sobre logs y manejo de errores.
- **Bloqueos:** `pytest-cov` no está instalado en `mi_env`, por lo que no calculamos un porcentaje de cobertura. La suite sí pudo ejecutarse completa.
- **Estado del sprint:** PR #69 abierto y pendiente de revisión. Los cambios locales en `data/registros.json` y los PDF quedaron fuera del PR.

## Fuentes

- [Memoria de desarrollo](Memoria_desarrollo_App_Climatica_Python%20(1).docx.pdf), periodo 23–27 de noviembre.
- Historial de commits, PRs e Issues del repositorio.
- GitHub Project **App Climática Python — AI 4 Inclusion**, especialmente las tarjetas S2-07 y S2-08.
