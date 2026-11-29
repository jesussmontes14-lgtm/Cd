---
name: novela-shorts
description: Crea mini novelas de drama para YouTube Shorts — series de 36 capítulos de ~1 minuto con personajes fijos, mezcla de drama, algo de comedia y superación personal, giros creíbles y datos reales poco conocidos que perturban. Cubre la premisa, la biblia de la serie, el mapa de los 36 capítulos, la anatomía de cada capítulo, cliffhangers, continuidad visual de personajes con IA, títulos, miniaturas, publicación y métricas. Úsala para cualquier encargo del canal de novelas: nueva serie, nuevo capítulo, personajes, giros, títulos o análisis de resultados del canal.
---

# Skill: novela-shorts

Objetivo del canal: crecimiento rápido por **urgencia de ver el siguiente capítulo**. Cada
capítulo se gana el swipe y deja una pregunta que solo se responde en el siguiente.

## 1. Reglas del formato
- **Serie** = 36 capítulos · **capítulo** = 55-60 s, vertical 9:16, un solo conflicto por capítulo.
- **Personajes fijos** dentro de una serie (misma cara, ropa base, voz y forma de hablar).
- **Serie nueva = mundo, historia y personajes nuevos.** Antes de crear personajes, revisa
  `proyectos/canal-novelas/PERSONAJES-USADOS.md`: ningún nombre, cara ni arquetipo idéntico se repite.
- Tono: drama 70 % · comedia 15 % (un respiro por capítulo, nunca en el cliffhanger) · superación 15 %
  que crece hacia el final. Valores: no rendirse, levantarse después de perder, la amistad, el rival
  que te obliga a mejorar, cada quien con su camino.
- Original siempre: valores de anime shōnen como inspiración, jamás sus personajes o estética.

## 2. Premisa (prueba antes de escribir nada)
Una frase: **[protagonista con una herida] quiere [meta concreta] pero [obstáculo poderoso]; si
falla, [pérdida grave].** Pasa la premisa por:
- ¿Se entiende en 3 segundos y genera "¿y luego qué?"?
- ¿Da para 36 conflictos sin estirar? (si no, es una película, no una serie)
- ¿Tiene un mundo con un "secreto" real que el espectador no conoce? (fuente de datos perturbadores)
- ¿El protagonista puede caer muy bajo y levantarse de forma creíble?
Entrega 1 premisa recomendada (ley de una versión); 3 solo si las piden.

## 3. Biblia de la serie (`proyectos/canal-novelas/series/<slug>/BIBLIA.md`)
Título · logline · mundo y época · tema/valor central · 4-6 personajes (protagonista, antagonista,
aliado cómico, mentor, rival que se vuelve aliado, interés emocional) con: herida, deseo, miedo,
frase recurrente, tic cómico o rasgo, arco de inicio a fin, y **prompt de referencia visual** fijo
(skill `visuales-ia` §4 y §7). Reglas del mundo que no se rompen. Lista de giros planificados con
sus pistas sembradas.

## 4. Mapa de los 36 capítulos
| Bloque | Caps | Qué pasa |
|--------|------|----------|
| INICIO | 1 | Arranque en medio del conflicto: la peor escena posible en el segundo 0. |
| | 2-3 | Quién es, qué perdió, qué quiere. Incidente que lo cambia todo (cap 3). |
| | 4-8 | Primeros intentos y primeras humillaciones; aparece el aliado cómico y el antagonista. |
| | 9 | Punto de no retorno: decide pelear. |
| NUDO | 10-14 | Mentor, primeras victorias pequeñas con costo. |
| | 15 | Victoria importante… que revela un problema mayor. |
| | 16-17 | Escala la amenaza; rival en escena. |
| | 18 | **Giro de mitad**: una revelación cambia lo que creíamos (sembrado desde caps anteriores). |
| | 19-23 | Traición o pérdida; el plan se cae. |
| | 24 | **Caída máxima**: todo perdido. |
| | 25-27 | Duelo, recuerdo del valor central, decide levantarse. |
| DESENLACE | 28-31 | Preparación/entrenamiento (con humor), aliados que vuelven, el rival ayuda. |
| | 32 | **Giro final** creíble (pagado con pistas). |
| | 33-34 | Clímax en dos partes. |
| | 35 | Resolución: el costo de ganar y en quién se convirtió. |
| | 36 | Cierre emocional + epílogo de 5 s que presenta la PRÓXIMA serie (otros personajes). |
Ritmo: un mini giro cada 3-4 capítulos; un cliffhanger fuerte cada capítulo.

## 5. Datos perturbadores reales
- Un dato por cada 3-4 capítulos, dicho por un personaje dentro de la trama (nunca como clase).
- Debe ser **verdadero, verificable y con fuente seria** (institución, estudio, registro histórico,
  medio confiable). Se anota en `series/<slug>/FUENTES.md`: capítulo · dato · fuente · fecha.
- Si hay herramienta de búsqueda, se verifica antes de escribirlo; si no, se marca
  `[VERIFICAR]` y no se publica hasta confirmarlo.
- Prohibido: datos médicos que se presenten como consejo, instrucciones peligrosas, teorías
  conspirativas, estadísticas inventadas o exageradas. Perturbar ≠ alarmar con mentiras.
- El mejor dato perturbador sirve a la trama: explica un giro o sube lo que está en juego.

## 6. Anatomía de un capítulo (55-60 s)
  0-3 s    Gancho: la línea o imagen más fuerte del capítulo (cap 2+: 1 línea de "antes" solo si
           hace falta; nunca un resumen largo). Usa la skill `ganchos`.
  3-15 s   Escala el conflicto del capítulo.
  15-45 s  Desarrollo: confrontación, un respiro cómico breve, el dato perturbador si toca.
  45-55 s  Giro o revelación del capítulo.
  55-60 s  **Cliffhanger**: frase o imagen cortada en el peor momento + texto "Cap. N+1".
Tipos de cliffhanger (rotarlos): revelación a medias · amenaza inminente · decisión imposible ·
llegada inesperada · mentira descubierta · cuenta regresiva · "lo que no sabía es que…".
Reglas: ≤ 2,5 palabras/seg, diálogos cortos, subtítulos quemados, se entiende sin audio,
máximo 3 personajes por escena, 8-14 planos por capítulo.

## 7. Entrega por capítulo
FICHA (serie · cap · bloque del mapa · conflicto · dato · tipo de cliffhanger) · TABLA DE PLANOS
(con fuente GRABAR/IA) · GUION con diálogos · prompts de `visuales-ia` · TÍTULO · texto de
miniatura/primer frame · descripción con link a la playlist · comentario fijado · autocrítica.

## 8. Publicación y crecimiento
- Título: `<Nombre de la serie> · Cap. N — <gancho de 3-5 palabras>`.
- Playlist por serie en orden; comentario fijado con el link al siguiente capítulo.
- Cadencia sugerida: 1-3 capítulos al día; nunca dejar una serie a medias.
- Marcar "no es contenido para niños" y declarar contenido sintético realista (skill `compliance`).
- Métricas por capítulo (las analiza `aprender`): % que lo vio vs. deslizó, retención media,
  % que llegó al cliffhanger, espectadores que vuelven, suscriptores por capítulo, paso al
  capítulo siguiente (vistas cap N+1 / cap N). Una serie que pierde > 50 % entre capítulos
  seguidos tiene un problema de cliffhanger o de ritmo, no de gancho.

## 9. Continuidad
`series/<slug>/CONTINUIDAD.md`: qué sabe cada personaje en cada capítulo, objetos, heridas,
ropa, lugares y las pistas sembradas para cada giro. Se actualiza en cada capítulo entregado.

## Lecciones aprendidas
<!-- La skill `aprender` añade aquí lo confirmado. Formato: - AAAA-MM-DD · lección · evidencia -->
