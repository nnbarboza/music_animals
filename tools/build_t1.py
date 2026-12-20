"""Genera content/t1.json (temporada 1 · La banda despierta). Nunca editar el JSON a mano.
Uso: python3 tools/build_t1.py
Notas: [midi, pulsos]; midi 0 = silencio. DO central = 60.
"""
import json, os

def P(pj, txt, cara='feliz', sonar=None, img=None, abajo=False):
    d = {'pj': pj, 'cara': cara, 'txt': txt}
    if abajo: d['abajo'] = True  # texto debajo de la imagen (cuando la ilustración no tiene hueco)
    if sonar: d['sonar'] = sonar
    if img: d['img'] = img  # ilustración de cómic en img/comic/ (si falta, se arma con stickers)
    return d

UNIDADES = [
  {
    'id': 1, 'titulo': 'El mapa del teclado', 'pj': 'dominic', 'presenta': ['dominic', 'miranda'],
    'objetivo': 'Encontrar las teclas negras de a 2 y de a 3, todos los DO, y distinguir agudo de grave.',
    'juegos': ['islas', 'escondite', 'agudograve'],
    'historia': [
      P('dominic', '¡Hola! Soy Dominic. El teclado es un mapa lleno de islas.', 'feliz', img='u1_1.webp'),
      P('dominic', '¿Ves las teclas negras? Van de a DOS y de a TRES, como islas en el mar.', 'piensa', img='u1_2.webp'),
      P('dominic', 'Yo, DO, vivo siempre justo a la izquierda de las DOS negras. ¡Hay un DO en cada isla!', 'risa', [60], img='u1_3.webp'),
      P('miranda', 'Y yo te enseño a escuchar: a la derecha los sonidos agudos… a la izquierda, los graves.', 'escucha', [84, 36], img='u1_4.webp'),
    ],
    'recordatorio': P('dominic', 'Recordá: DO vive a la izquierda de las dos teclas negras.', 'feliz'),
    'cancion': {'titulo': 'El tren de Dominic', 'pj': 'dominic', 'bpm': 92,
                'partes': [[[60, 1], [60, 1], [60, 1], [60, 1]], [[72, 2], [72, 2]], [[48, 1], [48, 1], [48, 1], [48, 1]], [[60, 4]]],
                'letra': ['Chu - chu - chu - chu', 'DO a - gu - do', 'DO gra - ve va', '¡Lle - gó!'],
                'ayuda': ['DO del medio', 'DO de la derecha (agudo)', 'DO de la izquierda (grave)', 'DO del medio, largo']},
    'escucha': ['pianistas', 'acuario'], 'teoria': ['agudo_grave', 'piano_forte'],
  },
  {
    'id': 2, 'titulo': 'El pulso de Renata', 'pj': 'renata', 'presenta': ['renata'],
    'objetivo': 'Mantener el pulso y distinguir TA (negra), TAA (blanca) y el silencio.',
    'juegos': ['pulso', 'leerritmo', 'eco'],
    'historia': [
      P('renata', '¡Hola! Soy Renata. Mi caparazón es un tambor… ¡PUM!', 'risa', img='u2_1.webp'),
      P('renata', 'La música tiene un corazón que late siempre igual: se llama PULSO.', 'escucha', img='u2_2.webp'),
      P('renata', 'TA es un paso: la negra ♩. TAA es un paso largo que dura dos: la blanca 𝅗𝅥.', 'piensa', img='u2_3.webp'),
      P('renata', 'Y el silencio también cuenta: es un paso en el que… ¡shhh! no tocamos.', 'feliz', img='u2_4.webp', abajo=True),
    ],
    'recordatorio': P('renata', 'TA = un paso. TAA = dos pasos. Silencio = shhh.', 'feliz'),
    'cancion': {'titulo': 'La marcha de Renata', 'pj': 'renata', 'bpm': 88,
                'partes': [[[60, 1], [60, 1], [60, 1], [0, 1]], [[60, 2], [60, 2]], [[60, 1], [60, 1], [0, 1], [60, 1]], [[60, 2], [0, 2]]],
                'letra': ['TA TA TA (shh)', 'TAA TAA', 'TA TA (shh) TA', 'TAA (shh)'],
                'ayuda': ['Tres TA y un silencio', 'Dos TAA largas', 'Atento al silencio', 'Una larga y descanso']},
    'escucha': ['tortugas', 'gallinas'], 'teoria': ['tempo', 'silencio'],
  },
  {'id': 3, 'titulo': 'DO, RE, MI', 'pj': 'marisol', 'presenta': ['marisol', 'simon'], 'pronto': True,
   'objetivo': 'Tocar DO-RE-MI con los dedos 1-2-3, oír si una melodía sube o baja y cantar las 3 notas.'},
  {'id': 4, 'titulo': 'La casa de las notas', 'pj': 'lautaro', 'presenta': ['lautaro'], 'pronto': True,
   'objetivo': 'Leer DO, RE y MI en el pentagrama.'},
  {'id': 5, 'titulo': 'Hasta SOL', 'pj': 'fanny', 'presenta': ['fanny'], 'pronto': True,
   'objetivo': 'Las 5 notas de la posición de DO, secuencias de 4 notas e inventar melodías.'},
  {'id': 6, 'titulo': 'Mi primer concierto', 'pj': 'simon', 'presenta': [], 'pronto': True,
   'objetivo': 'Tocar 2 canciones enteras, una con papá, y grabar el concierto.'},
]

def Q(q, ops):  # ops: (texto, correcto, explicación)
    return {'q': q, 'ops': [{'t': t, 'ok': ok, 'fb': fb} for t, ok, fb in ops]}

ESCUCHA = {
  'pianistas': {'spotify': 'https://open.spotify.com/track/0ceo3MhHMB7JHRda1p2Zxf', 'pj': 'dominic', 'titulo': 'Pianistas', 'buscar': 'Saint-Saëns Pianistas El carnaval de los animales',
    'intro': [P('dominic', 'Mi pieza del «Carnaval de los animales» se llama «Pianistas». ¡Son como yo!', 'piano'),
              P('dominic', 'Escuchala con papá y después te hago preguntas. ¡Atenta a lo que practican!', 'escucha')],
    'preguntas': [Q('¿Qué practican los pianistas?', [('Escalas: DO-RE-MI-FA-SOL… subiendo y bajando', True, '¡Sí! Repiten escalas, como hacen los pianistas para entrenar los dedos.'),
                                                       ('Una canción de cuna', False, 'Escuchá otra vez: suben y bajan sin parar… ¡son escalas!')]),
                  Q('¿Tocan perfecto?', [('No: se equivocan a propósito, para hacer reír', True, '¡Exacto! Saint-Saëns pidió que sonaran como principiantes. ¡Es un chiste musical!'),
                                         ('Sí, perfecto', False, 'Fijate: a veces se traban y repiten. ¡Es a propósito!')])]},
  'acuario': {'spotify': 'https://open.spotify.com/track/3kuOakVRv9k0ULtVW4auZW', 'pj': 'miranda', 'titulo': 'Acuario', 'buscar': 'Saint-Saëns Acuario El carnaval de los animales',
    'intro': [P('miranda', 'Mi pieza se llama «Acuario». Cerrá los ojos y escuchá cómo flota el agua.', 'escucha')],
    'preguntas': [Q('¿Cómo suena?', [('Mágico y brillante, como agua', True, '¡Sí! Los sonidos suben y bajan como burbujas.'),
                                     ('Fuerte, como una tormenta', False, 'Escuchá otra vez: es suave, ¡como el fondo del mar!')]),
                  Q('Hay un sonido como de campanitas de cristal. ¿Lo oíste?', [('¡Sí!', True, 'Ese brillo lo hace una celesta o una armónica de cristal: suena como gotas de luz.'),
                                                                               ('No lo noté', True, 'Volvé a escucharla: arriba de todo hay un brillito, como gotas de luz. Lo hace una celesta.')])]},
  'tortugas': {'spotify': 'https://open.spotify.com/track/5Un9h6xPqnHSvguexXnbEg', 'pj': 'renata', 'titulo': 'Tortugas', 'buscar': 'Saint-Saëns Tortugas El carnaval de los animales',
    'intro': [P('renata', 'Mi pieza es «Tortugas». Esconde una canción famosísima y rapidísima…', 'risa'),
              P('renata', '…¡tocada lentísimo, como camino yo! Escuchala y adiviná cuál es.', 'escucha')],
    'preguntas': [Q('¿Cómo va la música?', [('Lenta', True, '¡Sí! Lenta como una tortuga.'), ('Rápida', False, 'Escuchá otra vez… ¡es lentita!')]),
                  Q('¿Qué canción famosa esconde?', [('El cancán', True, '¡Sí! El cancán es un baile rapidísimo… y acá suena en cámara lenta.'),
                                                     ('Cumpleaños feliz', False, 'No… es un baile muy rápido y famoso, con patadas al aire.'),
                                                     ('Estrellita', False, 'No… es un baile muy rápido y famoso, con patadas al aire.')]),
                  Q('¿Quiénes tocan la melodía?', [('Las cuerdas (violines)', True, '¡Bien! Las cuerdas tocan la melodía y el piano acompaña.'),
                                                   ('Las trompetas', False, 'Son instrumentos de cuerda, como los violines.')])]},
  'gallinas': {'spotify': 'https://open.spotify.com/track/6Uz3BfWPO4yvfOHbjQmJYK', 'pj': 'marisol', 'titulo': 'Gallinas y gallos', 'buscar': 'Saint-Saëns Gallinas y gallos El carnaval de los animales',
    'intro': [P('marisol', '¡Cuac! Mi pieza favorita es «Gallinas y gallos». Los instrumentos imitan a mis primas…', 'risa')],
    'preguntas': [Q('¿Cómo es la música?', [('Rápida y a saltitos, como picoteando', True, '¡Sí! Notas cortitas, como picotazos.'),
                                            ('Lenta y larga', False, 'Escuchá otra vez: ¡pic, pic, pic! Son notas cortitas.')]),
                  Q('¿Hay un sonido que imita al gallo?', [('Sí, ¡quiquiriquí!', True, '¡Eso! Un instrumento hace el canto del gallo.'),
                                                           ('No', False, 'Prestá atención: en un momento suena algo parecido a un quiquiriquí.')])]},
  'orejas': {'spotify': 'https://open.spotify.com/track/3O6FnfOnvdJR9WR83yM8CI', 'pj': 'fanny', 'titulo': 'Personajes de orejas largas', 'buscar': 'Saint-Saëns Personajes de orejas largas El carnaval de los animales',
    'intro': [P('fanny', '¡Una pieza sobre orejas largas! Bueno… es sobre burros, pero yo me la quedo.', 'risa')],
    'preguntas': [Q('¿A qué animal imitan los violines?', [('Al burro', True, '¡Hiii-haaa! Los violines imitan el rebuzno.'), ('A un pájaro', False, 'Escuchá: hiii-haaa… ¡es un burro!')]),
                  Q('¿Cómo saltan los sonidos?', [('Agudo-grave, agudo-grave', True, '¡Sí! Saltan de muy agudo a muy grave.'), ('Siempre igual', False, 'Escuchá: saltan de arriba abajo, ¡hiii-haaa!')])]},
  'cuco': {'spotify': 'https://open.spotify.com/track/6iNNrG9tCm2f6F0SLvr4M6', 'pj': 'lautaro', 'titulo': 'El cuco en el bosque', 'buscar': 'Saint-Saëns El cuco en lo profundo del bosque Carnaval de los animales',
    'intro': [P('lautaro', 'Mi pieza pasa en un bosque oscuro. Alguien se esconde ahí y canta… ¡cu-cú!', 'piensa')],
    'preguntas': [Q('¿Qué instrumento hace de cuco?', [('El clarinete', True, '¡Sí! El clarinete hace cu-cú y el piano es el bosque.'),
                                                       ('El tambor', False, 'No… es un instrumento de viento.'), ('El violín', False, 'No… es un instrumento de viento.')]),
                  Q('El cuco canta dos notas: ¿suben o bajan?', [('Bajan: cu (arriba) - cú (abajo)', True, '¡Exacto! Como el cucú de un reloj.'),
                                                                ('Suben', False, 'Escuchá: la segunda nota es más grave.')])]},
  'cisne': {'spotify': 'https://open.spotify.com/track/5Aa3InQJHLUtSvTDtXXMsW', 'pj': 'simon', 'titulo': 'El cisne', 'buscar': 'Saint-Saëns El cisne El carnaval de los animales',
    'intro': [P('simon', 'Los pingüinos no volamos… pero mi pieza favorita es «El cisne». Es tranquilísima.', 'escucha')],
    'preguntas': [Q('¿Qué instrumento canta la melodía?', [('El violonchelo', True, '¡Sí! Es como un violín gigante con voz grave y suave.'),
                                                           ('La flauta', False, 'Es un instrumento de cuerda grande, que se toca sentado.'), ('La trompeta', False, 'Es un instrumento de cuerda grande.')]),
                  Q('¿Cómo se mueve el cisne?', [('Lento y suave, deslizándose', True, '¡Así es! El piano son las ondas del agua.'), ('Saltando rápido', False, 'Escuchá otra vez: es lento y tranquilo.')])]},
}

TEORIA = {
  'agudo_grave': {'pj': 'miranda', 'titulo': 'Agudo y grave', 'gen': 'agudograve',
    'panel': [P('miranda', 'Los sonidos agudos son finitos, como un pajarito.', 'escucha', [84]),
              P('miranda', 'Los graves son gorditos, como un oso.', 'risa', [36]),
              P('miranda', 'Los instrumentos chiquitos suenan agudo y los grandes suenan grave. ¡Probemos!', 'feliz')]},
  'piano_forte': {'pj': 'dominic', 'titulo': '¿Por qué se llama piano?', 'gen': 'dinamica',
    'panel': [P('dominic', '¿Sabías que el piano antes se llamaba «pianoforte»?', 'sorpresa'),
              P('dominic', 'En italiano, piano es SUAVE y forte es FUERTE. ¡Puede tocar de las dos maneras!', 'piano'),
              P('dominic', 'En las partituras se escribe p para suave y f para fuerte.', 'feliz')]},
  'tempo': {'pj': 'renata', 'titulo': 'Allegro y adagio', 'gen': 'tempo',
    'panel': [P('renata', 'El TEMPO es la velocidad de la música.', 'piensa'),
              P('renata', 'Allegro quiere decir rápido y alegre. Adagio, lento y tranquilo… ¡mi favorito!', 'risa'),
              P('renata', 'Escuchá la misma melodía y decime si va allegro o adagio.', 'escucha')]},
  'silencio': {'pj': 'renata', 'titulo': 'El silencio también es música', 'gen': 'silencio',
    'panel': [P('renata', 'En la música, el silencio es un descanso que también se cuenta.', 'escucha'),
              P('renata', 'El pulso sigue latiendo aunque no toquemos. ¡Shhh!', 'feliz'),
              P('renata', 'Escuchá: ¿hay un silencio escondido en el ritmo?', 'piensa')]},
  'mayor_menor': {'pj': 'fanny', 'titulo': 'Alegre o triste', 'gen': 'acordes',
    'panel': [P('fanny', 'Un acorde son varias notas que suenan juntas.', 'piano', ['acorde', 60, 64, 67]),
              P('fanny', 'El acorde MAYOR suena alegre y el MENOR, triste o misterioso.', 'piensa', ['acorde', 60, 63, 67]),
              P('fanny', '¿Tu oído los distingue?', 'risa')]},
}

BANDA = {
  'dominic': {'hab': 'Teclado', 'niveles': ['Conoce el teclado', 'Encuentra las islas negras', 'Encuentra todos los DO', 'Toca DO-RE-MI con 3 dedos', 'Recorre hasta SOL']},
  'renata': {'hab': 'Ritmo', 'niveles': ['Siente el pulso', 'Mantiene 8 pulsos', 'Lee TA y TAA', 'Usa los silencios', 'Ritmo de batería']},
  'miranda': {'hab': 'Oído', 'niveles': ['Distingue agudo y grave', 'Oye si sube o baja', 'Reconoce DO, RE y MI', 'Reconoce 5 notas', 'Oído de medusa']},
  'lautaro': {'hab': 'Lectura', 'niveles': ['Conoce el pentagrama', 'Lee DO', 'Lee DO-RE-MI', 'Lee hasta SOL', 'Lee canciones']},
  'fanny': {'hab': 'Creatividad', 'niveles': ['Inventa melodías', 'Inventa con ritmo', 'Varía melodías', 'Compone canciones', 'Compositora']},
  'marisol': {'hab': 'Voz', 'niveles': ['Canta una nota', 'Canta afinada', 'Canta DO-RE-MI', 'Canta canciones', 'Voz de estrella']},
  'simon': {'hab': 'Memoria', 'niveles': ['Recuerda 2 notas', 'Recuerda 3 notas', 'Recuerda 4 notas', 'Recuerda 5 notas', 'Memoria de pingüino']},
}

CAJA = {
  'filas': [{'id': 'bombo', 'pj': 'renata', 'nombre': 'Bombo'}, {'id': 'caja', 'pj': 'dominic', 'nombre': 'Caja'},
            {'id': 'plato', 'pj': 'simon', 'nombre': 'Platillo'}, {'id': 'cuac', 'pj': 'marisol', 'nombre': 'Cuac'}],
  'misiones': [
    {'id': 'rock', 'titulo': 'Ritmo de rock', 'pj': 'renata', 'txt': 'Bombo en 1 y 5, caja en 3 y 7.', 'obj': {'bombo': [0, 4], 'caja': [2, 6]}},
    {'id': 'reloj', 'titulo': 'Tic tac', 'pj': 'simon', 'txt': 'Platillo en los 8 pasos y bombo en el 1.', 'obj': {'plato': [0, 1, 2, 3, 4, 5, 6, 7], 'bombo': [0]}},
    {'id': 'pato', 'titulo': 'El baile del pato', 'pj': 'marisol', 'txt': 'Bombo en 1, 3, 5 y 7. ¡Cuac en 4 y 8!', 'obj': {'bombo': [0, 2, 4, 6], 'cuac': [3, 7]}},
  ]}

# a qué personaje (habilidad) suma cada actividad
HAB = {'islas': 'dominic', 'escondite': 'dominic', 'oido': 'dominic', 'agudograve': 'miranda', 'subebaja': 'miranda', 'quien': 'miranda',
       'pulso': 'renata', 'eco': 'renata', 'leerritmo': 'renata', 'caja': 'renata', 'crear': 'fanny', 'canto': 'marisol',
       'simondice': 'simon', 'lectura': 'lautaro', 'piano': 'dominic'}

# mini juego para despertar a cada personaje (se filtra por lo habilitado en la unidad)
DESPERTAR = {'dominic': ['escondite', 'islas', 'oido'], 'miranda': ['agudograve', 'subebaja', 'quien'], 'renata': ['eco', 'pulso', 'leerritmo'],
             'fanny': ['crear'], 'marisol': ['canto'], 'simon': ['simondice'], 'lautaro': ['lectura']}

out = {'v': 1, 'temporada': 'La banda despierta', 'unidades': UNIDADES, 'escucha': ESCUCHA, 'teoria': TEORIA,
       'banda': BANDA, 'caja': CAJA, 'hab': HAB, 'despertar': DESPERTAR, 'xpNiveles': [0, 25, 60, 110, 180]}
os.makedirs('content', exist_ok=True)
with open('content/t1.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, separators=(',', ':'))
print('content/t1.json', os.path.getsize('content/t1.json'), 'bytes')
