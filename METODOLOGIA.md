# Music Animals · Metodología y rediseño (v0.6)

> Para revisar antes de programar. Marcá lo que cambiarías.

---

## 1. Principios (lo que guía todas las decisiones)

1. **La app acompaña al piano; no lo reemplaza.** Cada ensayo termina con Gina tocando el Roland.
2. **Primero se escucha, después se toca y al final se lee** (Kodály y Suzuki). La lectura va siguiendo a Thompson, sin adelantarse.
3. **Un objetivo por actividad.** Nunca le pedimos a la vez leer, tocar y llevar el ritmo con algo nuevo.
4. **Repaso espaciado:** lo aprendido vuelve en los días siguientes, en el calentamiento.
5. **No hay forma de perder.** Hay pistas, la dificultad baja sola y siempre se termina con un logro.
6. **El progreso se ve como crecimiento de la banda,** no como notas ni ranking.
7. **Sesiones cortas:** de 10 a 15 minutos, 3 veces por semana.

---

## 2. La temporada 1: «La banda despierta»

Cada unidad tiene un objetivo musical, una canción y unos 6 ensayos. **Se avanza por logros, no por fechas.**

| # | Unidad | Objetivo (lo que tiene que lograr) | Habilidades | Canción |
|---|---|---|---|---|
| 1 | **El mapa del teclado** | Encuentra los grupos de 2 y 3 teclas negras y todos los DO, y distingue agudo de grave | Teclado, oído | *El tren de Dominic* (original, solo DO con ritmo) |
| 2 | **El pulso de Renata** | Mantiene un pulso de 8 tiempos y distingue negra (TA) de blanca (TAA) y del silencio | Ritmo | *El tren de Dominic* a tempo, con negras y blancas |
| 3 | **DO, RE, MI** | Toca DO-RE-MI con los dedos 1-2-3, reconoce de oído si una melodía sube o baja y canta las 3 notas | Teclado, oído, voz | *Hot Cross Buns* («Bollitos calientes», tradicional) |
| 4 | **La casa de las notas** | Lee DO, RE y MI en el pentagrama (el DO con su rayita debajo, el RE colgado, el MI sobre la primera línea) | Lectura | *María tenía un corderito* (tradicional), leída |
| 5 | **Hasta SOL** | Conoce las 5 notas de la posición de DO, repite secuencias de 4 notas e inventa una melodía con 5 notas | Teclado, memoria, creatividad | *Martinillo* (tradicional) y *Oda a la alegría* (Beethoven, fragmento) |
| 6 | **Mi primer concierto** | Toca 2 canciones de principio a fin, una con papá acompañando, y graba su concierto | Todas | Repertorio de la temporada + *Estrellita* con papá |

- **La profe manda:** en Ajustes marcás las notas que ya leyó en clase, y la lectura de las unidades 4 y 5 no se adelanta a eso.
- **Las canciones** son tradicionales o de autores fallecidos hace mucho (dominio público) u originales nuestras. Las de High School Musical y similares quedan para tocar de oído con vos, fuera de la app.

### Cuándo se completa una unidad
- Hizo al menos **4 ensayos** de la unidad.
- Superó la **prueba del personaje** de la unidad: una versión corta del juego principal, con 3 de 4 aciertos.
- Tocó la **canción de la unidad** en el piano. Cuenta si la app la detecta por micrófono o MIDI, o si vos confirmás con «¡La tocó!».

Al completarla: viñeta de cómic de celebración, el personaje sube de nivel y la canción entra al cancionero.

---

## 3. El ensayo del día (10–15 min)

Es el botón principal de la app. Gina toca **«Ensayo de hoy»** y la app la guía:

| Paso | Qué hace | Duración | Ejemplo en la unidad 3 |
|---|---|---|---|
| 1 · **Calentamiento** | Despierta a 2 o 3 personajes con mini juegos de unidades anteriores (repaso espaciado) | 2–3 min | Dominic: encontrar DO · Renata: eco rítmico |
| 2 · **La historia** | 2 a 4 viñetas de cómic presentan la idea de hoy | 1 min | MariSOL quiere cantar pero solo conoce DO… Renata le enseña RE |
| 3 · **Práctica** | El juego del concepto, con la dificultad adaptada | 3–4 min | ¿Sube o baja? con DO-RE-MI · Oí y tocá |
| 4 · **Al piano** | La canción de la unidad por partes: escucha → toca un trozo → une los trozos → completa | 3–4 min | Bollitos calientes: «MI-RE-DO» × 2, después el medio |
| 5 · **Creación** | Inventa algo con lo aprendido | 1–2 min | Fanny: inventá una melodía solo con DO-RE-MI |
| 6 · **Cierre** | Ve qué consiguió hoy, dice cómo le fue y recibe su estrella | 30 s | «Hoy aprendiste RE y tocaste media canción» |

- **Se puede parar en cualquier paso:** lo hecho cuenta igual.
- **Sin papá:** si está en casa de la madre, con el móvil, hace un «ensayo sin piano» con calentamiento, historia y práctica de oído, ritmo y voz.

---

## 4. Progreso

1. **Mi camino:** el mapa de la temporada, con las 6 unidades como paradas y las estrellas de cada ensayo. Se ve dónde está y qué viene.
2. **Mi banda:** los 7 personajes, cada uno con su nivel del 1 al 5 según su habilidad. Por ejemplo, «Renata nivel 3: ¡mantenés el pulso con blancas!». Cada subida de nivel dice en palabras qué sabe hacer ahora.

   | Personaje | Habilidad |
   |---|---|
   | Dominic | Teclado |
   | Renata | Ritmo |
   | Miranda | Oído |
   | Lautaro | Lectura |
   | Fanny | Creatividad |
   | MariSOL | Voz |
   | Simón | Memoria |

3. **Cancionero:** las canciones aprendidas, para volver a tocarlas, más las melodías que inventó.
4. **Semana:** la tira de soles que ya existe.
5. **Para papá** (con PIN): ensayos por semana, en qué se traba cada habilidad, qué conviene repasar y qué le podés comentar a la profe.

---

## 5. Rediseño de UX/UI

### Qué falla hoy
- Hay pantallas con muchas cosas sueltas y ninguna acción principal clara.
- Los textos son largos y la tipografía es inconsistente.
- Los juegos no tienen un marco común: cada uno se ve distinto.
- Los festejos son pobres: solo un cuadro de texto.
- En el móvil no está pensada la distribución.

### Sistema
- **Pantalla de juego con un esqueleto fijo:**
  - Arriba, una barra con salir, el título con su icono y el progreso en estrellitas.
  - A la izquierda, el personaje grande que «habla» en un bocadillo.
  - En el centro, la zona de juego.
  - Abajo, los controles: teclado, botones y la pista.
- **Una sola acción principal por pantalla:** un botón amarillo grande, y el resto secundario.
- **Textos de 6 a 8 palabras como máximo,** en bocadillo y dichos por el personaje.
- **Viñetas de cómic** para historias y festejos, usando las tramas de puntos y las líneas de acción de la guía de estilo.
- **Respuesta inmediata:**
  - Al acertar: el personaje salta, aparece un estallido de estrellas y suena un acorde.
  - Al equivocarse: el personaje hace un gesto suave, sin rojo y sin sonido feo.
- **Transiciones cortas** de 200–300 ms entre pantallas y animación de entrada de los personajes.
- **Tipografía:** Lilita One para títulos y bocadillos cortos, Nunito Sans para el resto, siempre con los mismos tamaños.
- **Pantalla de bienvenida** con el logo y el cartel.

### Pantallas
1. **Inicio:** la casa con el ritual de despertar, y arriba un panel con la unidad actual, la barra de progreso y el botón grande **«Ensayo de hoy»**.
2. **Ensayo:** los 6 pasos, con un indicador de en qué paso va.
3. **Mi camino:** el mapa de la temporada.
4. **Mi banda:** los personajes y sus niveles.
5. **Cancionero.**
6. **Para papá y ajustes.**

La navegación es una barra inferior con 4 iconos: Casa · Camino · Banda · Canciones.

### Móvil
Vertical y con su propia distribución: el «ensayo sin piano» y los juegos de oído, ritmo y voz. Los juegos de teclado completo quedan solo para el iPad.

---

## 6. Imágenes que va a hacer falta generar
- Las viñetas de la historia de cada unidad: unas 3 por unidad, en 2D cómic. Te paso los prompts unidad por unidad.
- El fondo del mapa de la temporada: un camino que recorre 6 lugares.
- El logo y el cartel, que ya estás haciendo.

---

## 7. Orden de trabajo
1. **v0.6 · Estructura:** contenido en `content/*.json`, motor del ensayo, mapa, banda con niveles, nuevo marco de juego y unidades 1 a 3 jugables.
2. **v0.7:** unidades 4 a 6, cancionero, canción por partes con detección y pantalla para papá.
3. **v0.8:** modo móvil y modo dúo.

## Preguntas para cerrar
1. ¿Te parece bien el ritmo de unas 2 semanas por unidad, o lo hacemos más rápido?
2. ¿Querés PIN en la pantalla para papá, o alcanza con mantener pulsado un botón escondido?
3. Las viñetas de la historia: ¿las hacemos en 2D cómic, como los libros?
