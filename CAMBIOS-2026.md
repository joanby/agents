# Cambios 2026 (rama `update-2026`)

Los modelos del vídeo se han apagado o tienen fecha de apagado. `main` sigue igual que en los vídeos.
Revisado el 24-dic-2026 contra las páginas de retiradas de cada proveedor.

## Modelos

| En el vídeo | Ahora |
|---|---|
| gpt-4o-mini, gpt-4o, gpt-4.1-mini | gpt-6-luna |
| gpt-4.1-nano | gpt-5.6-luna |
| o3-mini | gpt-5.6-sol |
| claude-3-7-sonnet | claude-sonnet-5-6 |
| gemini-2.0-flash | gemini-3.6-flash |
| gemini-2.5-flash | gemini-3.5-flash-lite |
| deepseek-chat | deepseek-flash |
| llama-3.3-70b-versatile (Groq) | openai/gpt-oss-120b |

## Lo que verás distinto en el código

- **`reasoning_effort="none"`**: `gpt-6-luna` razona por defecto y así no admite herramientas en Chat Completions (semana 1, LangGraph, AutoGen y CrewAI).
- **AutoGen**: no conoce el modelo nuevo y exige `model_info=`.
- **CrewAI**: cada `crew.py` crea el `LLM` de los agentes GPT (función `gpt`), porque CrewAI envía `stop`.
- **CrewAI con Claude**: clase `Claude` (la conversación no puede acabar en turno del asistente) y `max_tokens=16000`.
- **Claude (semana 1, lab 2)**: la respuesta puede empezar con un bloque de razonamiento; se lee el bloque de texto.
- **DeepSeek en `traders.py`**: razonamiento desactivado.

## Polygon se llama Massive (semana 6)

`mcp_polygon` ya no existe. `mcp_params.py` y los laboratorios 3 y 4 lanzan `mcp_massive@v0.10.0` con `--with "mcp<2"`, y las instrucciones ya no nombran `get_snapshot_ticker`. No se ha probado con una clave.

## Lo que no se ha ejecutado

Ninguna llamada real a ningún modelo. Se ha comprobado con un servidor simulado qué envía cada librería.
No se han ejecutado los notebooks enteros. Las salidas guardadas son las antiguas.

## Lo que puede fallar

- **Gemini con herramientas** (`trading_floor.py` con `USE_MANY_MODELS=true`): los modelos Gemini 3 exigen devolver
  `thought_signature` y la versión de `openai-agents` del curso no lo hace.
- **`grok-3-mini-beta`** no se ha cambiado: no se ha podido confirmar su estado.
- `guides/`, `1_foundations/Exercises/` y las celdas de texto siguen nombrando los modelos antiguos.
