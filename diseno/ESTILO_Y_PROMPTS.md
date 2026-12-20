# Music Animals · Biblia de estilo y prompts

> Documento vivo. Las imágenes se generan en ChatGPT y Claude las recorta (`tools/cortar.py`).
> Las láminas originales se guardan siempre en `diseno/originales/`.

---

## 1. Dos estilos, una regla

| | **3D "juguete"** | **2D "cómic"** |
|---|---|---|
| Para qué | Personajes protagonistas: retratos, pantalla de inicio, festejos, "despertar" de un personaje, cromos, subidas de nivel | Episodios de cómic, fondos, escenas, ilustraciones de instrucciones, iconos de juegos |
| Look | Juguete de vinilo suave, proporciones chibi, ojos grandes brillantes, luz de estudio cálida | Tinta negra-azulada, color plano con 1–2 sombras, tramas de puntos, viñetas dinámicas (inspiración: libros *Magic Animals*, sin copiar personajes ni composiciones) |
| Fondo al generar | Blanco liso | Blanco liso (personajes sueltos) o escena completa (viñetas/fondos) |

**Regla puente:** los personajes 3D pueden ir sobre fondos 2D (como en la guía de estilo). Nunca personajes 2D sobre fondos 3D.

**Regla de color de nota:** el color de la nota lo lleva **solo el accesorio** de cada personaje (y los puntos del teclado en la app). El cuerpo tiene colores naturales y no codifica nada.

Colores de nota (estándar tipo Boomwhackers):

| Nota | Personaje | Color | HEX |
|---|---|---|---|
| DO | Dominic | rojo | `#E53935` |
| RE | Renata | naranja | `#FB8C00` |
| MI | Miranda | amarillo | `#FDD835` |
| FA | Fanny Bunny | verde | `#7CB342` |
| SOL | MariSOL | turquesa | `#26A69A` |
| LA | Lautaro | violeta | `#7E57C2` |
| SI | Simón | rosa | `#EC407A` |

Paleta UI (de la guía): Midnight `#22243A` · Electric `#F4B942` · Coral `#EE6658` · Mint `#55B9A5` · Paper `#E9E5DC`.
Tipografías: **Lilita One** (títulos, nombres) · **Nunito Sans ExtraBold** (botones, subtítulos) · **Nunito Sans** (texto).

---

## 2. Biblia de personajes

Todos tienen proporciones chibi: cabeza ≈ 45 % de la altura total, cuerpo redondeado y patas cortas. Altura relativa en fotos de grupo: Lautaro 1.1 · Dominic, Fanny (sin orejas), MariSOL, Simón 1.0 · Renata 0.85 · Miranda flota a la altura de los ojos de los demás.

| Personaje | Animal y cuerpo | Accesorio (color de nota) | Personalidad | Su juego en la app |
|---|---|---|---|---|
| **Dominic** (DO) | Gato atigrado gris claro con rayas gris oscuro, pecho blanco, ojos ámbar | Collar **rojo** con cascabel dorado | Curioso, líder, el que guía y presenta | El escondite de Dominic (teclado) · guía principal |
| **Renata** (RE) | Tortuga verde oliva suave, caparazón caramelo con dibujo hexagonal | Pañuelo **naranja** en la cabeza, anudado como de batería | Paciente y constante, nunca pierde el pulso | Eco rítmico y Batería de animales (su caparazón es un tambor) |
| **Miranda** (MI) | Medusa de campana nacarada e iridiscente (blanco perla con reflejos aqua y rosa, **sin lila**) | Puntas de los tentáculos y una horquilla de estrella **amarillas** | Soñadora, sensible, oye cosas que nadie oye | ¿Sube o baja?, ¿Quién canta?, Igual o distinto, El intruso |
| **Fanny Bunny** (FA) | Conejo crema con panza blanca y orejas largas con interior rosado | Pajarita **verde** grande | Inventora, bromista, siempre con ideas | Una canción para un animal, Cambiá el final, Banda sonora |
| **MariSOL** (SOL) | Pata amarilla con pico naranja y un mechón en la cabeza | Impermeable corto **turquesa** | Cantante, expresiva, un poco teatrera | Cantale a MariSOL, Canto y después toco |
| **Lautaro** (LA) | Zorro naranja con pecho blanco y cola de punta blanca | Pañuelo al cuello **violeta** y una mochila pequeña violeta | Explorador, astuto, le encantan los mapas (las partituras son sus mapas) | La casa de los animales, Lluvia de notas |
| **Simón** (SI) | Pingüino negro y blanco, panza blanca, pico y patas naranja | Bufanda **rosa** | Memoria de elefante, ordenado, simpático | Simón dice musical, Pregunta y respuesta |

> Cambios respecto a la primera versión: el collar de Dominic pasa de naranja a rojo, Miranda deja el lila (para no confundirla con LA), Lautaro cambia el pañuelo coral por uno violeta, Simón cambia la bufanda naranja por una rosa, y se agregan la pajarita de Fanny, el pañuelo de Renata y el impermeable de MariSOL. El nombre es **Fanny Bunny**, no Funny.

---

## 3. Bloques de estilo (pegar siempre al principio del prompt)

### [ESTILO 3D]
```
Style: premium 3D character render like a soft vinyl collectible toy. Chibi proportions (head about 45% of total height), rounded chunky shapes, large glossy dark eyes with two white catchlights, small blush on cheeks, subtle soft-touch matte material with gentle subsurface scattering, fine fur suggested by soft texture (not realistic strands). Warm soft studio lighting from top-left, gentle rim light, soft contact shadow. Cute, friendly, expressive, made for children aged 8. Clean silhouette. Plain solid white background. No text, no letters, no logos, no watermark.
```

### [ESTILO 2D]
```
Style: children's illustrated comic book art. Clean confident ink outlines in dark navy (#22243A) with varying line weight, flat colors with one or two cel-shading tones, subtle halftone dot texture in shadows and backgrounds, expressive cartoon faces with big eyes, dynamic poses, warm bright palette (navy #22243A, sunny yellow #F4B942, coral #EE6658, mint #55B9A5, paper cream #E9E5DC). Cute and cool at the same time, for children aged 8. No text, no letters, no speech bubbles with words, no logos, no watermark.
```

---

## 4. Lote 1 — Fichas 3D de personaje (empezar por aquí)

**Cómo:** un chat de ChatGPT **por personaje**. Primero se genera la ficha; si sale bien, en ese mismo chat se piden las expresiones. Formato **1536×1024**. Si un detalle sale mal, pedí solo ese cambio ("keep everything identical, only change X"), no regeneres desde cero.
Guardá cada ficha aprobada; desde ahí será **la referencia que se adjunta en todos los prompts futuros** de ese personaje.

### 1A · Ficha de vistas (una por personaje)
```
[ESTILO 3D]

Character turnaround sheet of ONE character, 4 views in a single row, evenly spaced, same size, same lighting: front view, three-quarter view, side view, back view. Neutral relaxed standing pose, arms at sides. Plain solid white background, no grid lines, no text.

Character: [FICHA DEL PERSONAJE]
```

### 1B · Ficha de expresiones (en el mismo chat, adjuntando la 1A)
```
Using EXACTLY the same character design as the attached reference (same proportions, colors, accessory, materials), create an expression sheet: 2 rows x 3 columns, each cell a waist-up portrait, front-facing, same size, plain white background, generous white space between cells so nothing overlaps. Expressions: 1 happy smile, 2 big celebration with arms up and sparkles, 3 surprised, 4 thinking with paw/hand on chin, 5 encouraging thumbs-up or wink, 6 sleepy with eyes closed (used for "not awake yet"). No text.
```

### Fichas para reemplazar [FICHA DEL PERSONAJE]

**Dominic**
```
Dominic, a young male tabby cat. Light grey fur with darker grey tiger stripes on head, back and tail, white chest and white paws, amber eyes, small pink nose, long curved tail. Wears a red collar (#E53935) with a small golden bell. Curious, confident leader expression.
```

**Renata**
```
Renata, a young female turtle walking upright. Soft olive-green skin, round friendly face, rounded caramel-brown shell with a simple hexagon pattern. Wears an orange bandana (#FB8C00) tied on her head like a drummer, knot on the side. Calm, patient, warm smile.
```

**Miranda**
```
Miranda, a cute female jellyfish that floats in the air. Rounded bell-shaped head made of pearly white iridescent jelly with soft aqua and pink reflections (NOT purple, NOT lilac), slightly translucent, big eyes on the bell. Six to eight soft wavy ribbon tentacles whose tips glow sunny yellow (#FDD835). Wears a small yellow star-shaped hair clip (#FDD835) on top of her bell. Dreamy, gentle expression. Floating, no legs.
```

**Fanny Bunny**
```
Fanny Bunny, a young female rabbit. Cream-colored fur, white belly, very long upright ears with light pink inner ears, big front teeth visible when smiling, fluffy round tail. Wears a big green bow tie (#7CB342). Playful, mischievous, inventive expression.
```

**MariSOL**
```
MariSOL, a young female duck. Bright butter-yellow feathers, orange beak and orange webbed feet, a small curly tuft of feathers on top of her head. Wears a short turquoise raincoat (#26A69A) with big round buttons, open at the front. Expressive, theatrical, cheerful.
```

**Lautaro**
```
Lautaro, a young male fox. Bright orange fur, white chest and white muzzle, dark brown lower legs, big fluffy tail with a white tip, pointed ears with dark tips. Wears a violet neckerchief (#7E57C2) and a small violet backpack. Smart, adventurous, confident smile.
```

**Simón**
```
Simón, a young male penguin. Black back and head, white belly and white face patch, orange beak and orange feet, round chubby body, short flippers. Wears a pink knitted scarf (#EC407A) with fringed ends. Friendly, tidy, clever expression.
```

---

## 5. Lote 2 — Versión 2D de cada personaje (después de aprobar el Lote 1)

En un chat nuevo por personaje, **adjuntando la ficha 3D aprobada**:
```
[ESTILO 2D]

Redraw the character from the attached 3D reference as a 2D comic illustration. Keep EXACTLY the same design: same proportions, silhouette, fur/skin colors, markings and accessory (same color). Turnaround in a single row: front, three-quarter, side, back. Neutral standing pose. Plain solid white background, no text.
```
Después, en el mismo chat:
```
Same 2D character, 6 dynamic comic poses in a 2x3 grid with lots of white space between them, plain white background, no text: 1 running excited, 2 pointing at something, 3 laughing, 4 scared/surprised jump, 5 playing a small piano keyboard, 6 waving hello.
```

---

## 6. Lote 3 — Foto de grupo (cuando estén los 7 aprobados)
```
[ESTILO 3D]

Group portrait of seven characters standing together in a gentle arc, all fully visible, no overlapping faces, consistent scale: [Lautaro 1.1, Dominic 1.0, Fanny Bunny 1.0 not counting ears, MariSOL 1.0, Simón 1.0, Renata 0.85, Miranda floating at eye level]. Order left to right: Dominic, Renata, Miranda, Fanny Bunny, MariSOL, Lautaro, Simón. Use the attached reference sheets for every character's exact design. Plain white background, no text.
```
(Adjuntar las 7 fichas 3D. Si ChatGPT pierde consistencia con 7 referencias, hacelo en dos tandas y lo componemos nosotros.)

---

## 7. Checklist de revisión de cada imagen
- [ ] El accesorio es del color exacto de su nota.
- [ ] Miranda no es lila/violeta.
- [ ] No hay texto, letras ni marcas.
- [ ] Fondo blanco liso, sin sombras grises grandes (dificultan el recorte).
- [ ] Nada cortado por el borde (orejas de Fanny, cola de Lautaro, tentáculos de Miranda).
- [ ] Las celdas no se tocan entre sí.
- [ ] Izquierda/derecha correctas en las vistas.
