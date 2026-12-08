"""Genera el vídeo vertical y su pista original mediante Pillow y FFmpeg."""
from math import cos, pi, sin, sqrt
from pathlib import Path
import subprocess
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from choque import bloque, c, caida, choque, energias, hueco, l, phi0

RAIZ = Path(__file__).resolve().parent
VIDEO = RAIZ / "video"
FONDO, TINTA, VINO = "#faf5e9", "#222534", "#782e43"
ORO, SALMON = "#edbd69", "#ec947f"
COLORES = ("#e5a54a", "#438d86", "#538ac8", "#bb5978")
DATOS = np.array(caida())
TI, _, WI = DATOS[-1]
_, V = choque(l * WI)
TC = hueco / V
TM = TC + pi / (2 * sqrt(c))
TF = TC + pi / sqrt(c)
DX = bloque(TM, V)[2]
E0 = energias(phi0, 0, 0, 0)[0]


def fuente(tamano, familia="Lato", estilo="Bold"):
    """Devuelve la fuente Pillow para el tamaño en px y la familia indicados."""
    rutas = {
        "Lato": f"lato/Lato-{estilo}.ttf",
        "Mono": "dejavu/DejaVuSansMono.ttf",
    }
    return ImageFont.truetype("/usr/share/fonts/truetype/" + rutas[familia], tamano)


F = {i: fuente(i) for i in (23, 26, 30, 34, 38, 44, 50, 54, 64, 78, 96)}
MONO = fuente(18, "Mono")


def numero(valor, decimales=3):
    """Formatea un valor con coma decimal y la precisión solicitada."""
    return f"{valor:.{decimales}f}".replace(".", ",")


def base():
    """Devuelve el lienzo RGB de 1080 × 1920 con cabecera y pie."""
    im = Image.new("RGB", (1080, 1920), FONDO)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 1080, 210), fill=TINTA)
    d.rectangle((0, 210, 1080, 219), fill=ORO)
    logo = Image.open(RAIZ / "assets/logo-v2.png").convert("RGB")
    im.paste(logo.resize((148, 148), Image.Resampling.LANCZOS), (54, 30))
    d.text((232, 48), "REOX LAB", font=F[30], fill=ORO)
    d.text((232, 93), "Péndulo contra resorte", font=F[50], fill="white")
    d.line((60, 1805, 1020, 1805), fill=VINO, width=3)
    d.text((540, 1855), "Simulado con Python", anchor="mm", font=F[30], fill=VINO)
    return im


BASE = base()


def panel_codigo():
    """Rasteriza todas las líneas de choque.py y devuelve la tira desplazable."""
    lineas = (RAIZ / "choque.py").read_text().splitlines()
    im = Image.new("RGB", (960, len(lineas) * 37 + 40), TINTA)
    d = ImageDraw.Draw(im)
    for i, linea in enumerate(lineas, 1):
        y = 15 + 37 * (i - 1)
        d.text((50, y), str(i), font=MONO, fill=ORO, anchor="ra")
        color = "#a6d7c8" if linea.lstrip().startswith(("def ", "import ", "from ")) else "#f9f1df"
        d.text((68, y), linea, font=MONO, fill=color)
        assert d.textlength(linea, font=MONO) <= 880, i
    return im


CODIGO = panel_codigo()
ALTURA_CODIGO = 1300


def diagrama(d, phi, recorrido, delta):
    """Dibuja el estado físico. phi en radianes, recorrido y delta en metros."""
    ax, ay, escala = 321, 575, 307
    bx, by, radio = ax, ay + escala, 31
    piso, pared = by + radio, 972
    izquierda = bx + radio + recorrido * escala
    derecha = izquierda + 123
    inicio = bx + radio + 123 + (hueco + delta) * escala
    centro = (ax + escala * sin(phi), ay + escala * cos(phi))
    for j in range(0, 30, 2):
        p = -phi0 * (1 - j / 30)
        q = -phi0 * (1 - (j + 1) / 30)
        d.line([(ax + escala*sin(a), ay + escala*cos(a)) for a in (p, q)], fill=VINO, width=3)
    d.line((ax, ay, bx, by), fill="#ba9caa", width=3)
    d.line((ax, ay, *centro), fill=VINO, width=8)
    d.arc((ax-84, ay-84, ax+84, ay+84), 90, 90+phi0*180/pi, fill=VINO, width=4)
    d.ellipse((ax-9, ay-9, ax+9, ay+9), fill=VINO)
    d.ellipse((centro[0]-radio, centro[1]-radio, centro[0]+radio, centro[1]+radio), fill=TINTA)
    d.line((45, piso, pared, piso, pared, 795), fill=VINO, width=5)
    for y in range(801, piso, 17):
        d.line((pared, y+12, pared+20, y), fill=VINO, width=2)
    d.rectangle((izquierda, piso-79, derecha, piso), fill=SALMON, outline=VINO, width=4)
    d.text(((izquierda+derecha)/2, piso-39), "m₂", anchor="mm", fill=TINTA, font=F[34])
    puntos = [(inicio, by), (inicio+10, by)]
    for i in range(1, 14):
        puntos.append((inicio+10 + i*(pared-inicio-20)/14, by+(-1)**i*15))
    puntos.extend(((pared-10, by), (pared, by)))
    d.line(puntos, fill=VINO, width=4)
    d.text((ax-26, ay-57), "A", fill=VINO, font=F[30])
    d.text((ax+15, ay+40), "φ₀", fill=VINO, font=F[30])
    d.text(((ax+centro[0])/2-35, (ay+centro[1])/2-8), "ℓ", fill=VINO, font=F[38])
    d.text((centro[0]-43, centro[1]-63), "m₁", fill=TINTA, font=F[30])
    d.text((bx, piso+15), "B", anchor="ma", fill=VINO, font=F[30])
    referencia = bx + radio + 123 + hueco*escala
    d.text((referencia, piso+15), "C", anchor="ma", fill=VINO, font=F[30])
    d.text((pared, piso+15), "D", anchor="ma", fill=VINO, font=F[30])
    d.text(((inicio+pared)/2, by-62), "c", anchor="mm", fill=VINO, font=F[34])
    d.line((454, 577, 454, 676), fill=VINO, width=4)
    d.polygon(((445, 661), (463, 661), (454, 678)), fill=VINO)
    d.text((468, 603), "g", fill=VINO, font=F[30])
    d.text((60, piso+15), "μ = 0", fill=VINO, font=F[30])
    if delta > 0.001:
        y = by-115
        d.line((referencia, y, inicio, y), fill=VINO, width=3)
        for x in (referencia, inicio):
            d.line((x, y-8, x, y+8), fill=VINO, width=3)
        d.text(((referencia+inicio)/2, y-12), "Δx", anchor="ms", fill=VINO, font=F[30])
    elif recorrido == 0:
        d.line((bx, piso+73, bx+radio, piso+73), fill=VINO, width=3)
        for x in (bx, bx+radio):
            d.line((x, piso+65, x, piso+82), fill=VINO, width=3)
        d.text((bx+radio+12, piso+57), "x", fill=VINO, font=F[26])


def barras(d, valores):
    """Dibuja cuatro energías y su suma a partir de valores en joules."""
    for i, (rotulo, energia, color) in enumerate(zip(
        ("Potencial gravitatoria", "Cinética del péndulo", "Cinética del bloque", "Potencial elástica"),
        valores, COLORES
    )):
        y = 1160+i*123
        d.text((60, y), rotulo, fill=TINTA, font=F[34])
        d.text((1020, y), numero(energia)+" J", anchor="ra", fill=TINTA, font=F[34])
        d.rounded_rectangle((60, y+50, 1020, y+74), radius=12, fill="#e5ddcc")
        ancho = 960*min(energia/E0, 1)
        if ancho > 0:
            d.rounded_rectangle((60, y+50, 60+ancho, y+74), radius=min(12, ancho/2), fill=color)
    d.text((60, 1685), "Energía total", fill=VINO, font=F[38])
    d.text((1020, 1685), numero(sum(valores))+" J", anchor="ra", fill=VINO, font=F[38])


def estado(t):
    """Convierte segundos de vídeo en estado físico y rótulo de fase."""
    if t < 14:
        return "El sistema", "ℓ = 1 m   ·   φ₀ = 1 rad   ·   c = 40 N/m", -phi0, 0, 0, 0, 0
    if t < 22:
        s = (t-14)*TI/8
        phi = np.interp(s, DATOS[:, 0], DATOS[:, 1])
        w = np.interp(s, DATOS[:, 0], DATOS[:, 2])
        return "Caída del péndulo", "Tiempo físico  "+numero(s)+" s", phi, w, 0, 0, 0
    if t < 26:
        s = max(0, (t-23)*TC/3)
        r, v, dx = bloque(s, V)
        return "Choque elástico", "m₁ = m₂ = 1 kg   ·   contacto en B", 0, 0, r, v, dx
    s = TC+(t-26)*(TF+0.04-TC)/10
    r, v, dx = bloque(s, V)
    titulo = "Compresión del resorte" if s < TM else "Rebote del bloque"
    return titulo, "Tiempo físico  "+numero(TI+s)+" s", 0, 0, r, v, dx


def cuadro(t):
    """Devuelve un fotograma RGB para el tiempo de vídeo t en segundos."""
    im = BASE.copy()
    d = ImageDraw.Draw(im)
    if t < 10:
        d.text((60, 294), "choque.py", font=F[64], fill=VINO)
        progreso = min(1, max(0, (t-.6)/8.8))
        arriba = round((CODIGO.height-ALTURA_CODIGO)*progreso)
        im.paste(CODIGO.crop((0, arriba, 960, arriba+ALTURA_CODIGO)), (60, 423))
        d.rectangle((60, 1748, 1020, 1755), fill="#e5ddcc")
        d.rectangle((60, 1748, 60+960*progreso, 1755), fill=VINO)
    elif t < 36:
        titulo, subtitulo, phi, w, r, v, dx = estado(t)
        d.text((60, 290), titulo, font=F[64], fill=VINO)
        d.text((62, 385), subtitulo, font=F[34], fill=TINTA)
        diagrama(d, phi, r, dx)
        barras(d, energias(phi, w, v, dx))
    elif t < 42:
        d.text((60, 303), "Resultados de la corrida", font=F[64], fill=VINO)
        filas = (
            ("Péndulo al impacto", numero(l*WI)+" m/s"),
            ("Bloque tras el choque", numero(V)+" m/s"),
            ("Compresión máxima Δx", numero(DX)+" m"),
            ("Potencial al soltar el péndulo", numero(E0)+" J"),
            ("Cinética del bloque tras el choque", numero(energias(0,0,V,0)[2])+" J"),
            ("Elástica en la compresión máxima", numero(energias(0,0,0,DX)[3])+" J"),
        )
        for i, (rotulo, valor) in enumerate(filas):
            y = 485+i*203
            d.text((60, y), rotulo, fill=TINTA, font=F[34])
            d.text((60, y+49), valor, fill=VINO, font=F[64])
            d.line((60, y+145, 1020, y+145), fill="#e5ddcc", width=3)
    else:
        d.text((540, 734), "Suscríbete", anchor="mm", fill=VINO, font=F[54])
        d.text((540, 883), "Ciencia y tecnología", anchor="mm", fill=TINTA, font=F[78])
        d.text((540, 993), "sin humo", anchor="mm", fill=TINTA, font=F[96])
        d.text((540, 1160), "@reoxlab", anchor="mm", fill=VINO, font=F[50])
    return im


def audio(ruta):
    """Escribe 45 s de audio mono original a 48 kHz en la ruta WAV indicada."""
    tasa = 48000
    senal = np.zeros(45*tasa)
    notas = (130.81, 164.81, 196, 261.63, 146.83, 174.61, 220, 293.66)
    eventos = [(i*.5, notas[i%len(notas)], .11) for i in range(89)]
    eventos += [(22.75, 87.31, .24), (31, 261.63, .15), (42, 392, .16)]
    for inicio, hz, amplitud in eventos:
        t = np.arange(tasa//2)/tasa
        envolvente = (1-np.exp(-t*90))*np.exp(-t*7)*np.minimum(1, (0.5-t)*50)
        tono = amplitud*envolvente*(np.sin(2*pi*hz*t)+.25*np.sin(4*pi*hz*t))
        i = round(inicio*tasa)
        senal[i:i+len(t)] += tono
    with wave.open(str(ruta), "wb") as salida:
        salida.setparams((1, 2, tasa, 0, "NONE", "not compressed"))
        salida.writeframes((senal*32767).astype("<i2").tobytes())


def render():
    """Genera WAV y MP4; FFmpeg recibe 1350 fotogramas RGB a 30 fps."""
    VIDEO.mkdir(exist_ok=True)
    pista = VIDEO / "pista-cc0.wav"
    audio(pista)
    salida = VIDEO / "resortes-pendulo-9x16-v100.mp4"
    temporal = salida.with_suffix(".tmp.mp4")
    comando = [
        "ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pixel_format", "rgb24",
        "-video_size", "1080x1920", "-framerate", "30", "-i", "pipe:0", "-i", str(pista),
        "-c:v", "libx264", "-threads", "3", "-preset", "veryfast", "-crf", "18",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
        str(temporal),
    ]
    with subprocess.Popen(comando, stdin=subprocess.PIPE) as proceso:
        with proceso.stdin:
            for i in range(1350):
                proceso.stdin.write(cuadro(i/30).tobytes())
        if proceso.wait():
            raise RuntimeError("FFmpeg no pudo codificar el vídeo")
    temporal.replace(salida)


if __name__ == "__main__":
    render()
