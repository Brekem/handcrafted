# Handcrafted (Hecho a mano)

Plugin de código abierto para Claude Code (skills, un agente y un comando) que ayuda a que un juego **no se vea, no
suene ni se lea como algo hecho por IA sin cuidado**, y arregla lo que la gente odia en cualquier juego: tirones,
escenas que no se pueden saltar, opciones rotas.

Es como un skill de diseño front-end, pero para juegos: dirección de arte, interfaz, escritura, audio, rendimiento,
respeto al jugador, página de tienda y declaración honesta del uso de IA.

> Handcrafted **no** ayuda a esconder el uso de IA ni a saltarse las reglas de declaración de las tiendas. La meta es
> un juego hecho con cuidado y declarado con honestidad.

## Por qué
Un estudio de 508,192 reseñas de Steam (Bazzaz y Cooper, 2026) encontró que los jugadores leen la IA generativa en un
juego como poca inversión de los desarrolladores. Handcrafted lo convierte en una lista ordenada: primero se revisa lo
que el jugador ve primero (página de tienda, cinemáticas, arte, interfaz). Ese orden es un criterio propio del plugin
y lo dice así; el catálogo y las fuentes están en `skills/slop-audit/references/tells.md`.

## Qué trae

| Skill | Qué hace |
|-------|----------|
| `slop-audit` | Auditoría ordenada de señales de IA, valores por defecto genéricos y diseño hostil al jugador |
| `art-direction` | Biblia de estilo, quitar el look de motor por defecto, unificar assets mezclados, iluminación |
| `game-ui-craft` | Interfaz que pertenece al mundo del juego: tipografía, jerarquía, HUD, menú de opciones |
| `writing-voice` | Fichas de voz de personajes, misiones con algo en juego y un linter de frases de IA (inglés y español) |
| `audio-voice` | Voces, motivos musicales y efectos en capas que no suenan generados |
| `perf-pass` | Presupuesto, benchmark repetible y arreglo de tirones (notas para Unreal, Godot y Unity) |
| `respect-player` | Contenido que se puede saltar, opciones, accesibilidad, guardado, justicia |
| `ai-disclosure` | Inventario de uso de IA y declaración honesta para la tienda (Steam: pregenerado y en vivo) |
| `store-page` | Cápsula, capturas, tráiler y textos que muestran el juego real |

Agente: `skeptical-reviewer`, una revisión con ojos frescos como un reseñador escéptico de Steam. Tiene una sección
de calibración para no acusar de IA a un estilo simple pero coherente.

Comando: `/disclosure`. Cada skill también se llama directo, por ejemplo `/handcrafted:slop-audit` o
`/handcrafted:perf-pass 60 fps 1080p`.

## Instalar (Claude Code)

```
/plugin marketplace add Brekem/handcrafted
/plugin install handcrafted@handcrafted
```

Los skills son archivos `SKILL.md` normales, así que otros agentes que leen ese formato (Codex, Cursor y otros)
pueden usar la carpeta `skills/` directamente.

## Linter de texto
`skills/writing-voice/scripts/lint_text.py` solo necesita Python 3:

```
python skills/writing-voice/scripts/lint_text.py ruta/al/juego
```

Imprime `archivo:línea: [término] texto` y sale con código 1 si encuentra algo, así que sirve en CI.

- `--list mis-terminos.md` usa tu propia lista de términos.
- `--allow palabras.txt`, o un archivo `.handcrafted-allow` en la carpeta que revisas, ignora palabras que tu juego
  usa a propósito ("delve" en un juego de mazmorras).
- `--warn` solo avisa, sin romper el build.

Que no encuentre nada no significa que el texto lo escribió una persona: solo atrapa hábitos comunes de redacción.

## Probar el plugin
- `python tools/validate_plugin.py` revisa los manifiestos, los encabezados y los archivos referenciados.
- `python -m unittest discover -s tests` corre las pruebas del linter y del validador. GitHub Actions corre ambos en
  cada push.
- `evals/` tiene un juego falso con señales plantadas y un calificador. Corre `slop-audit` sobre
  `evals/fixture-game`, guarda el reporte y luego `python evals/score.py reporte.md` para ver cuántas encontró. Ver
  `evals/README.md`.

## Estado
v0.3: su autor lo usa en un proyecto real de Unreal; el juego de prueba es la primera revisión repetible. Se
agradecen comentarios y contribuciones; ver `CONTRIBUTING.md`.

## Licencia
MIT
