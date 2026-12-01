# Retrospectivas

## Sprint 1 — Desarrollo del MVP (23–26 de noviembre de 2026)

### Qué ha funcionado bien

- Dividir la aplicación en módulos permitió avanzar en menú, captura, validaciones y almacenamiento sin concentrar toda la lógica en un solo archivo.
- Trabajar con ramas y Pull Requests facilitó integrar los cambios por partes y revisar cada funcionalidad.
- Las pruebas y la integración continua ayudaron a detectar problemas mientras se incorporaban validaciones y persistencia.
- El registro se guarda conservando los datos anteriores; también se controlan los duplicados y los errores de lectura/escritura.

### Qué debemos mejorar

- Mantener el README al día cuando cambie el alcance o se integre una nueva opción.
- Acordar pronto cómo probar la entrada por consola para que la interfaz y los tests usen el mismo mecanismo.
- Evitar que experimentos de herramientas auxiliares interfieran con el flujo principal; la prueba del revisor local con Ollama se revirtió.

### Acciones concretas para el siguiente sprint

- Seguir integrando funcionalidades mediante PRs pequeños y mantener CI activa.
- Probar en cada cambio tanto entradas válidas como inválidas.
- Revisar la documentación al cerrar cada funcionalidad.
- Completar consulta por zona y alertas conservando la separación entre interfaz y lógica del proyecto.

## Sprint 2 — Consultas, alertas y entrega (revisión al 1 de diciembre de 2026)

### Qué ha funcionado bien

- La consulta por zona y las alertas de calor, viento y lluvia se incorporaron al menú mediante cambios incrementales.
- La suite automatizada cubre validaciones, almacenamiento, consultas y alertas. En `mi_env`, las 120 pruebas ejecutadas el 1 de diciembre pasaron.
- El PR #69 reúne nuevas pruebas del flujo entre validación y alertas, con casos normales, de riesgo y de datos inválidos.

### Qué debemos mejorar

- La cobertura se verifica con la suite, pero no tenemos todavía una medición porcentual: `pytest-cov` no está instalado en `mi_env`.
- Aún quedan trabajo de logs y manejo robusto de errores, revisión del PR #69 y la revisión final del repositorio indicada en S2-09.
- Mantener sincronizados README, tablero y código para que describan el mismo estado del MVP.

### Acciones concretas para el siguiente sprint

- Pedir y atender la revisión del PR #69 antes de integrarlo en `main`.
- Completar S2-08, centrada en logs y manejo de errores, y cerrar S2-09 comprobando que el README y el resto de la documentación coincidan con el estado del proyecto.
- Acordar si necesitamos incorporar `pytest-cov` para medir cobertura y, si se incorpora, documentar cómo ejecutar el informe.
- Revisar el estado de todas las tarjetas antes de preparar la demo y comunicar claramente qué está terminado y qué sigue pendiente.

## Referencias

- Historial de commits, Pull Requests e Issues del repositorio.
- GitHub Project **App Climática Python — AI 4 Inclusion**.
- [Memoria de desarrollo](Memoria_desarrollo_App_Climatica_Python%20(1).docx.pdf), especialmente el periodo del 23 al 27 de noviembre.
