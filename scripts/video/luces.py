#!/usr/bin/env python3
"""
LUCES — aplica la luz de fondo de color al video editado de Jesús (formato "luces").

La luz entra en cada corte con un destello corto, se queda "respirando" mientras dura el plano
y cambia de color en el siguiente corte. Se mezcla en modo "screen": tiñe el fondo oscuro y los
bordes sin lavar al alimento del centro.

USO
  # 1) Con archivo de tiempos (recomendado)
  python3 scripts/video/luces.py entrada.mp4 --cues luces.txt -o entregas/salida.mp4

  # 2) Sin tiempos: detecta los cortes y asigna los colores en orden, un color por plano
  python3 scripts/video/luces.py entrada.mp4 --auto off,rojo,verde,split:rojo:verde -o salida.mp4

  # Vista previa (un fotograma por luz) sin renderizar el video
  python3 scripts/video/luces.py entrada.mp4 --cues luces.txt --preview entregas/preview.png

ARCHIVO DE TIEMPOS (cada línea dura hasta la siguiente)
  0:00    off
  0:01.5  rojo
  0:04    verde
  0:07    split rojo verde      # VS: mitad izquierda roja, mitad derecha verde
  0:10    morado
  0:14    off
Colores: los de PALETA (abajo) o un hex "#RRGGBB". "off" = sin luz.
"""
import argparse
import json
import math
import re
import subprocess
import sys

import numpy as np
from PIL import Image

# ---------------------------------------------------------------- PALETA (fuente única) ----
PALETA = {
    # Veredicto
    "verde": "#18E06E",     # buena compra / sí / ayuda
    "rojo": "#FF1E1E",      # mala compra / no / te frena
    "ambar": "#FFA000",     # depende / con medida / la trampa
    # Color del alimento o del grupo
    "morado": "#9B30FF",
    "azul": "#2F6BFF",
    "naranja": "#FF6A00",
    "amarillo": "#FFD000",
    "rosa": "#FF3D9A",
    "blanco": "#FFEFD2",    # blanco cálido: ajo, cebolla, coliflor, yogur
    "cafe": "#C8641E",      # cacao, café, granos
}
ALIAS = {"ámbar": "ambar", "café": "cafe", "amarilla": "amarillo", "morada": "morado",
         "roja": "rojo", "blanca": "blanco", "naranjo": "naranja", "green": "verde",
         "red": "rojo", "purple": "morado"}

LIGHT_DIV = 6          # la luz se calcula a 1/6 de resolución y se escala (es un degradado suave)
ATTACK = 0.10          # s hasta el pico del destello
FLASH = 1.22           # pico del destello sobre la intensidad normal
SETTLE = 0.45          # s hasta quedar en intensidad normal
XFADE = 0.10           # s de cruce entre la luz anterior y la nueva
BREATH_AMP = 0.05      # respiración ±5 %
BREATH_HZ = 0.55


def die(msg):
    sys.exit(f"[luces] {msg}")


def color_rgb(name):
    n = name.strip().lower()
    n = ALIAS.get(n, n)
    if n in PALETA:
        n = PALETA[n]
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", n):
        die(f"color desconocido: {name!r}. Usa: {', '.join(PALETA)} o #RRGGBB")
    return np.array([int(n[i:i + 2], 16) for i in (1, 3, 5)], dtype=np.float32) / 255.0


def parse_time(s):
    parts = s.split(":")
    t = 0.0
    for p in parts:
        t = t * 60 + float(p)
    return t


def parse_spec(tokens):
    """['split','rojo','verde'] | ['verde'] | ['off'] -> dict"""
    tokens = [t for t in tokens if t]
    if not tokens or tokens[0].lower() in ("off", "-", "nada"):
        return {"kind": "off"}
    if tokens[0].lower() in ("split", "vs"):
        if len(tokens) != 3:
            die(f"split necesita dos colores: {' '.join(tokens)}")
        return {"kind": "split", "a": color_rgb(tokens[1]), "b": color_rgb(tokens[2]),
                "label": f"split {tokens[1]} {tokens[2]}"}
    return {"kind": "solid", "a": color_rgb(tokens[0]), "label": tokens[0]}


def read_cues(path):
    cues = []
    with open(path, encoding="utf-8") as f:
        for ln, line in enumerate(f, 1):
            parts = []
            for tok in line.split():          # un token "#..." que no sea hex abre comentario
                if tok.startswith("#") and not re.fullmatch(r"#[0-9a-fA-F]{6}", tok):
                    break
                parts.append(tok)
            if not parts:
                continue
            try:
                t = parse_time(parts[0])
            except ValueError:
                die(f"línea {ln}: tiempo inválido {parts[0]!r}")
            spec = parse_spec(parts[1:])
            spec["t"] = t
            cues.append(spec)
    if not cues:
        die("el archivo de tiempos está vacío")
    cues.sort(key=lambda c: c["t"])
    return cues


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
         "stream=width,height,r_frame_rate:format=duration", "-of", "json", path],
        capture_output=True, text=True)
    if out.returncode:
        die(f"no pude leer el video: {out.stderr.strip()}")
    j = json.loads(out.stdout)
    st = j["streams"][0]
    num, den = st["r_frame_rate"].split("/")
    fps = float(num) / float(den)
    if not 10 <= fps <= 120:
        fps = 30.0
    return int(st["width"]), int(st["height"]), fps, float(j["format"]["duration"])


def detect_cuts(path, n_cuts, min_gap=0.35):
    """Toma los n_cuts cambios de plano más fuertes (sabemos cuántos planos hay por los colores)."""
    out = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", path, "-an", "-vf", "scdet=threshold=0.3",
         "-f", "null", "-"], capture_output=True, text=True)
    cand = [(float(s), float(t)) for s, t in
            re.findall(r"lavfi\.scd\.score: ([0-9.]+), lavfi\.scd\.time: ([0-9.]+)", out.stderr)]
    cand.sort(reverse=True)
    picked = []
    for score, t in cand:
        if len(picked) == n_cuts:
            break
        if t > min_gap and all(abs(t - p[1]) >= min_gap for p in picked):
            picked.append((score, t))
    rest = [c for c in cand if c not in picked and all(abs(c[1] - p[1]) >= min_gap for p in picked)]
    if picked and rest and min(p[0] for p in picked) < 1.5 * rest[0][0]:
        print(f"[luces] OJO: corte dudoso (score {min(p[0] for p in picked):.1f} vs "
              f"{rest[0][0]:.1f} en {rest[0][1]:.2f}s). Revisa la vista previa o usa --cues.")
    return sorted(t for _, t in picked)


def auto_cues(path, colors):
    specs = [parse_spec(c.split(":")) for c in colors.split(",")]
    cuts = [0.0] + detect_cuts(path, len(specs) - 1)
    print(f"[luces] planos: " + ", ".join(f"{c:.2f}s" for c in cuts))
    if len(cuts) != len(specs):
        print(f"[luces] OJO: encontré {len(cuts)} planos para {len(specs)} colores.")
    cues = []
    for s, t in zip(specs, cuts):
        s = dict(s)
        s["t"] = t
        cues.append(s)
    return cues


# ------------------------------------------------------------------- MÁSCARAS DE LUZ -------
def build_masks(w, h):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    nx = (x + 0.5) / w * 2 - 1          # -1..1
    ny = (y + 0.5) / h * 2 - 1
    aspect = h / w
    # Borde: viñeta elíptica invertida (más luz en bordes y esquinas)
    r = np.sqrt(nx ** 2 + (ny * 0.92) ** 2) / math.sqrt(1 + 0.92 ** 2)
    edge = np.clip((r - 0.30) / 0.70, 0, 1) ** 1.25
    # Halo de contraluz detrás del sujeto (centro un poco arriba)
    d = np.sqrt(nx ** 2 + ((ny + 0.08) / aspect * 1.6) ** 2)
    halo = np.exp(-(d / 0.75) ** 2)
    base = np.clip(0.95 * edge + 0.30 * halo, 0, 1)
    # Split VS: mezcla izquierda/derecha con costura suave
    side = np.clip((nx + 0.06) / 0.12, 0, 1)        # 0 izquierda, 1 derecha
    side = side * side * (3 - 2 * side)
    return base[..., None], side[..., None]


def light_image(spec, base, side):
    if spec["kind"] == "off":
        return np.zeros(base.shape[:2] + (3,), np.float32)
    if spec["kind"] == "solid":
        return base * spec["a"]
    col = (1 - side) * spec["a"] + side * spec["b"]
    return base * col


def envelope(dt):
    """Intensidad en función del tiempo desde el corte."""
    if dt < ATTACK:
        k = dt / ATTACK
        v = FLASH * (k * k * (3 - 2 * k))
    elif dt < SETTLE:
        k = (dt - ATTACK) / (SETTLE - ATTACK)
        v = FLASH + (1 - FLASH) * (k * k * (3 - 2 * k))
    else:
        v = 1.0
    return v * (1 + BREATH_AMP * math.sin(2 * math.pi * BREATH_HZ * dt))


def frame_light(t, cues, imgs, strength):
    idx = 0
    for i, c in enumerate(cues):
        if c["t"] <= t + 1e-6:
            idx = i
    cur = cues[idx]
    if cur["t"] > t:                    # antes del primer cue
        return imgs[0] * 0
    dt = t - cur["t"]
    out = imgs[idx] * envelope(dt)
    if idx > 0 and dt < XFADE:
        prev = cues[idx - 1]
        k = dt / XFADE
        out = out * k + imgs[idx - 1] * envelope(cur["t"] - prev["t"]) * (1 - k)
    return np.clip(out * strength, 0, 1)


# ----------------------------------------------------------------------------- RENDER -------
def render(src, cues, dst, strength, crf):
    W, H, fps, dur = probe(src)
    lw, lh = max(2, W // LIGHT_DIV), max(2, H // LIGHT_DIV)
    base, side = build_masks(lw, lh)
    imgs = [light_image(c, base, side) for c in cues]
    n = int(math.ceil(dur * fps)) + int(fps)
    fc = (f"[0:v]fps={fps:.6f},scale={W}:{H},setsar=1,format=gbrp[m];"
          f"[1:v]scale={W}:{H}:flags=bicubic,gblur=sigma=6,format=gbrp[l];"
          f"[m][l]blend=all_mode=screen:shortest=1,format=yuv420p[v]")
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", src,
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{lw}x{lh}",
           "-framerate", f"{fps:.6f}", "-i", "pipe:0",
           "-filter_complex", fc, "-map", "[v]", "-map", "0:a?",
           "-c:v", "libx264", "-preset", "medium", "-crf", str(crf),
           "-c:a", "copy", "-movflags", "+faststart", "-t", f"{dur:.3f}", dst]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    try:
        for i in range(n):
            fr = frame_light(i / fps, cues, imgs, strength)
            p.stdin.write((fr * 255 + 0.5).astype(np.uint8).tobytes())
    except BrokenPipeError:
        pass
    p.stdin.close()
    if p.wait():
        die("ffmpeg falló al renderizar")
    print(f"[luces] listo: {dst}  ({W}x{H}, {fps:.2f} fps, {dur:.1f} s, {len(cues)} luces)")


def preview(src, cues, dst, strength):
    """Una columna por luz: fotograma original arriba, con luz abajo (a 0.6 s del corte)."""
    W, H, fps, dur = probe(src)
    lw, lh = max(2, W // LIGHT_DIV), max(2, H // LIGHT_DIV)
    base, side = build_masks(lw, lh)
    imgs = [light_image(c, base, side) for c in cues]
    tw, th = 270, int(270 * H / W)
    cols = []
    for i, c in enumerate(cues):
        t = min(c["t"] + 0.6, dur - 0.05)
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", src,
                              "-frames:v", "1", "-vf", f"scale={W}:{H}", "-f", "rawvideo",
                              "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        if len(raw) < W * H * 3:
            continue
        fr = np.frombuffer(raw[:W * H * 3], np.uint8).reshape(H, W, 3).astype(np.float32) / 255
        li = frame_light(t, cues, imgs, strength)
        li = np.asarray(Image.fromarray((li * 255).astype(np.uint8)).resize((W, H),
                        Image.BICUBIC), np.float32) / 255
        out = 1 - (1 - fr) * (1 - li)
        a = Image.fromarray((fr * 255).astype(np.uint8)).resize((tw, th))
        b = Image.fromarray((out * 255).astype(np.uint8)).resize((tw, th))
        col = Image.new("RGB", (tw, th * 2 + 6), (20, 20, 20))
        col.paste(a, (0, 0))
        col.paste(b, (0, th + 6))
        cols.append(col)
    sheet = Image.new("RGB", (len(cols) * (tw + 6) - 6, th * 2 + 6), (20, 20, 20))
    for i, col in enumerate(cols):
        sheet.paste(col, (i * (tw + 6), 0))
    sheet.save(dst)
    print(f"[luces] vista previa: {dst}")


def main():
    ap = argparse.ArgumentParser(description="Luz de fondo por plano para el formato LUCES")
    ap.add_argument("entrada")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--cues", help="archivo de tiempos")
    g.add_argument("--auto", help="colores en orden por plano, ej: off,rojo,verde,split:rojo:verde")
    ap.add_argument("-o", "--salida", help="video de salida (.mp4)")
    ap.add_argument("--preview", help="PNG con un fotograma por luz (antes/después)")
    ap.add_argument("--fuerza", type=float, default=0.9, help="intensidad global (0.5-1.2)")
    ap.add_argument("--crf", type=int, default=17)
    a = ap.parse_args()
    cues = read_cues(a.cues) if a.cues else auto_cues(a.entrada, a.auto)
    for c in cues:
        print(f"[luces] {c['t']:6.2f}s  {c.get('label', 'off')}")
    if a.preview:
        preview(a.entrada, cues, a.preview, a.fuerza)
    if a.salida:
        render(a.entrada, cues, a.salida, a.fuerza, a.crf)
    if not (a.preview or a.salida):
        die("indica -o salida.mp4 y/o --preview vista.png")


if __name__ == "__main__":
    main()
