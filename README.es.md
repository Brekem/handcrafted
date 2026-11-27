# Handcrafted (Hecho a mano)

Plugin de código abierto para Claude Code (skills, un agente y comandos) que ayuda a que un juego **no se vea, no suene
ni se lea como algo hecho por IA sin cuidado**, y arregla lo que la gente odia en cualquier juego: tirones, escenas que
no se pueden saltar, opciones rotas.

Es como un skill de diseño front-end, pero para juegos: dirección de arte, interfaz, escritura, audio, rendimiento,
respeto al jugador, página de tienda y declaración honesta del uso de IA.

> Handcrafted **no** ayuda a esconder el uso de IA ni a saltarse las reglas de declaración de las tiendas. La meta es un
> juego hecho con cuidado y declarado con honestidad. Los jugadores castigan más la IA escondida que la declarada.

## Qué trae
- **Skills:** `slop-audit`, `art-direction`, `game-ui-craft`, `writing-voice`, `audio-voice`, `perf-pass`,
  `respect-player`, `ai-disclosure`, `store-page`.
- **Agente:** `skeptical-reviewer` (reseñador escéptico de Steam).
- **Comando:** `/disclosure`. Cada skill también se llama directo, por ejemplo `/handcrafted:slop-audit`.

El linter de texto (`skills/writing-voice/scripts/lint_text.py`) detecta frases típicas de modelos de lenguaje en
inglés y español; solo necesita Python 3.

## Instalar
```
/plugin marketplace add Brekem/handcrafted
/plugin install handcrafted@handcrafted
```

Los skills son archivos `SKILL.md` normales: otros agentes que leen ese formato también pueden usarlos.

## Licencia
MIT. Ver `README.md` para el detalle en inglés.
