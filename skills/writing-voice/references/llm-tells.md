# LLM tells in game text

Hits are lines to look at, not automatic errors. The linter reads the `words` and `patterns` blocks below.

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
—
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
