# LLM tells in game text

Hits are lines to look at, not automatic errors. The linter reads the `words` and `patterns` blocks below.
The em dash pattern only matches a dash glued between two words ("the market—alive"), the English LLM habit; Spanish
dialogue that opens with a dash, also inside a JSON string ("—Hola —dijo Ana—.", "—Ya voy—dijo.") don't match.

## words
delve
tapestry
testament
vibrant
bustling
intricate
unwavering
beacon
embark
immerse yourself
unforgettable journey
rich tapestry
symphony of
labyrinthine
enigmatic
myriad
realm
whispers of
echoes of
navigate the complexities
in the heart of
a dance of
nestled
treasure trove
like never before
ever-evolving
seamless
elevate
unleash
harness the power

## patterns
it'?s not just .{1,40}, it'?s
not only .{1,40} but also
(?:\w+, ){2}and \w+[.!]
^(?!(?:.*[\s"'(:])?—).*\w—\w
little did (?:he|she|they|you|we) know
as an ai
i hope this helps
in conclusion
remember,

## Spanish (es)
adentrarse
sumérgete
inolvidable aventura
un tapiz de
vibrante
bullicioso
testimonio de
en el corazón de
una sinfonía de
no solo .{1,40} sino también
embárcate
adéntrate
descubre los secretos
un viaje inolvidable
experiencia inolvidable
experiencia única
experiencia inmersiva
aventura épica
épica aventura
cautivador
cautivadora
fascinante mundo
un mundo lleno de
repleto de secretos
como nunca antes
sin precedentes
cada decisión cuenta
al siguiente nivel
desata tu
cabe destacar
es importante recordar
en definitiva
en resumen,
no es solo un .{1,40}, es
recuerda: .{1,60}(?:corazón|esperanza|valor)
