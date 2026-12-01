---
name: luces
description: Formato LUCES de @jesusmontespmentor (el reel que se le hizo viral) — alimentos y hábitos juzgados con una luz de fondo de color que cambia en cada corte. Cubre las ideas, cómo grabarlo, cómo pasar los tiempos y cómo aplicar las luces al video editado con scripts/video/luces.py. Úsala cuando pidan "luces", "video de luces", "formato del viral", "buena compra vs mala compra", "alimentos por color", "bueno para tu [órgano]", o cuando Jesús mande un video editado para ponerle las luces.
---

# Skill: luces

Formato orgánico de @jesusmontespmentor que empuja a SIN PENA e INMERS. Reparto del trabajo:
- **Jesús**: graba, edita y junta las imágenes de cada momento (CapCut), sin luces.
- **Claude**: ideas, guía de grabación por video y, con el MP4 editado, aplica las luces con
  `scripts/video/luces.py`. Las luces son SIEMPRE las de este archivo: idénticas en cada video.
- Las luces NO llevan sonido (regla del creador, 2026-12-01).

Estado: sistema diseñado por Claude el 2026-12-01 SIN haber visto el reel original
(Instagram no es accesible desde el contenedor). Si Jesús comparte el MP4 del original, calibrar
la paleta y la forma de la luz contra él y anotarlo aquí.

## 1. Por qué funciona (mecanismo)
El color se procesa antes que el texto: el espectador "juzga" en < 1 s y se queda a ver si
acierta con el siguiente alimento (micro-apuesta en cada corte = retención). El veredicto por
color además da ganas de comentar "¿y el X qué color sería?".

## 2. Los 4 formatos de luz

| Formato | Para qué | Regla de color |
|---------|----------|----------------|
| VEREDICTO | buena/mala compra, te ayuda/te frena, mito/verdad, hábitos | verde = sí · rojo = no · ámbar = depende / con medida / la trampa |
| VS | dos productos en pantalla dividida | `split rojo verde`: perdedor a la izquierda en rojo, ganador a la derecha en verde (se lee izquierda → derecha y termina en lo bueno) |
| RANKING | del peor al mejor | rojo → ámbar → verde, en ese orden |
| COLOR | "bueno para tu [cerebro/huesos/energía...]" | la luz toma el color del grupo de alimentos; cada grupo se arma con alimentos de UN color |

Ámbar se usa poco: si todo es ámbar, el video pierde el veredicto.

## 3. Paleta (fuente única: `PALETA` en scripts/video/luces.py)
verde `#18E06E` · rojo `#FF1E1E` · ámbar `#FFA000` · morado `#9B30FF` · azul `#2F6BFF` ·
naranja `#FF6A00` · amarillo `#FFD000` · rosa `#FF3D9A` · blanco cálido `#FFEFD2` · café `#C8641E`

Grupos por color (formato COLOR), solo con afirmaciones defendibles:
- MORADO (arándanos, mora, uva oscura, repollo morado) → cerebro: antocianinas estudiadas en memoria.
- NARANJA (zanahoria, ahuyama, papaya, mango) → vista y piel: betacaroteno → vitamina A.
- VERDE oscuro (espinaca, brócoli, kale) → huesos: vitamina K y calcio vegetal.
- ROJO (tomate, pimentón, sandía) → licopeno: se absorbe mejor cocido y con aceite.
- BLANCO (ajo, cebolla, puerro) → colon: fibras prebióticas (fructanos) que alimentan la microbiota.
- AMARILLO (banano, piña, maíz) / CAFÉ (cacao 70 %+, avena, lentejas) según el tema.
Nunca: "cura", "desinflama", "limpia el riñón/colon", "quema grasa", "previene [enfermedad]".

## 4. Cómo se ve la luz (lo que hace el script)
- Luz de fondo: viñeta de color en bordes y esquinas + halo suave detrás del sujeto, mezclada en
  modo screen (tiñe lo oscuro, respeta el alimento).
- En cada corte: entra con destello (pico 122 % a 0,10 s, se asienta a 0,45 s), cruce de 0,10 s
  con la luz anterior y respiración ±5 % mientras dura el plano.
- Intensidad por defecto `--fuerza 0.9`. Subir a 1.0-1.1 si el set quedó claro; bajar a 0.7
  si el alimento se lava.

## 5. Guía de grabación (se le repite a Jesús en cada guía, resumida)
1. Fondo y mesa OSCUROS (negro o madera oscura). Sin luces de color en set: el color lo pongo yo.
2. Luz principal suave y lateral sobre el alimento; nada de luz directa al fondo.
3. Alimento centrado con aire alrededor (los bordes se tiñen). Vertical 1080×1920, 30 fps.
4. Un plano por alimento/hábito de 1,5-3 s, CORTE SECO entre planos (el destello vive en el corte).
5. VS: perdedor a la izquierda, ganador a la derecha, en el mismo plano.
6. Texto en CapCut: nombre del alimento arriba, blanco, Bebas Neue, lejos de los bordes.
7. Exportar MP4 1080×1920 con la música/voz final, sin luces.

## 6. Aplicar las luces (cuando llega el video editado)
1. Pedir (si no vino): el MP4 + los colores en orden de plano, o tiempos.
2. Con colores en orden (detecta los cortes solo):
   `python3 scripts/video/luces.py IN.mp4 --auto off,rojo,verde,split:rojo:verde --preview entregas/luces/X.png`
   `off` = plano sin luz (ej. intro hablando a cámara).
   Con tiempos: archivo de texto `0:00 off` / `0:01.5 rojo` / `0:07 split rojo verde` → `--cues`.
3. Mirar la vista previa (antes/después por plano) ANTES de renderizar; si un corte cayó mal,
   pasar a `--cues` con los tiempos exactos.
4. Render: mismo comando con `-o entregas/luces/NOMBRE_luces.mp4` y enviarlo con SendUserFile.
   `entregas/` está en .gitignore: los videos no van al repo.

## 7. Ideas
Banco y estado de ideas en `IDEAS.md` (esta carpeta). Toda idea pasa por `ganchos` (título ≤ 4
palabras, controversial) y por `compliance` (salud/nutrición) antes de entregarse.

## Lecciones aprendidas
<!-- `aprender` añade aquí lo confirmado. Formato: - AAAA-MM-DD · lección · evidencia -->
