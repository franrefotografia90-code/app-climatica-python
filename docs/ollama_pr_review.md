# Revisión automática de PR con Ollama

El workflow `ollama-pr-review.yml` usa PR-Agent con el modelo local `gpt-oss:latest` para comentar revisiones en Pull Requests.

## Requisitos de activación

Un administrador del repositorio debe registrar el Mac como runner autohospedado en **Settings → Actions → Runners** y asignarle la etiqueta adicional `ollama`. El runner debe estar conectado y disponible cuando se abra o actualice un PR.

En el Mac, Ollama debe estar en ejecución y tener instalado el modelo:

```bash
ollama pull gpt-oss:20b
```

La etiqueta `gpt-oss:latest` instalada actualmente corresponde a ese modelo. Configura Ollama con un contexto de al menos 8192 tokens para que PR-Agent pueda enviar el diff y sus instrucciones al modelo.

## Seguridad y alcance

- El workflow se activa al abrir un PR, al marcarlo como listo y al subir nuevos commits.
- Usa `pull_request_target` y no hace checkout del código del PR. PR-Agent obtiene el diff mediante la API de GitHub.
- El token solo puede leer contenido y publicar comentarios de Issues y Pull Requests.
- El agente deja comentarios de revisión; no aprueba, fusiona ni modifica archivos.
- La revisión se procesa en el Ollama local del Mac; el diff se consulta desde GitHub, pero no se envía a un proveedor externo de modelos.

Un runner autohospedado ejecuta trabajos en el equipo donde está instalado. Mantén este workflow en una rama de confianza, no añadas pasos que descarguen o ejecuten el código del PR y limita quién puede modificar la rama base.
