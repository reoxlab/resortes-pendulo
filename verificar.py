"""Verifica el balance físico de la corrida y las pistas del vídeo."""
import json
from math import cos, isclose, pi, sqrt
from pathlib import Path
import subprocess

import numpy as np
from PIL import Image

from choque import bloque, c, caida, choque, energias, g, hueco, l, m1, m2, phi0


def verificar_fisica():
    """Comprueba caída, choque, compresión y rebote; devuelve error máximo en J."""
    filas = caida()
    _, angulo, w = filas[-1]
    u = l*w
    assert filas[0][1:] == (-phi0, 0.0) and angulo == 0
    assert all(a[1] < b[1] for a, b in zip(filas, filas[1:]))
    referencia = sqrt(2*g*l*(1-cos(phi0)))
    assert isclose(u, referencia, rel_tol=2e-6)
    v1, v2 = choque(u)
    assert isclose(m1*u, m1*v1 + m2*v2)
    assert isclose(m1*u*u, m1*v1*v1 + m2*v2*v2)
    assert v1 == 0 and isclose(v2, u)
    tc = hueco/v2
    omega = sqrt(c/m2)
    tm = tc + pi/(2*omega)
    tf = tc + pi/omega
    _, vm, dx = bloque(tm, v2)
    assert abs(vm) < 1e-12 and isclose(dx, v2/omega)
    assert bloque(tc/2, v2)[2] == 0
    assert bloque(tm-.01, v2)[1] > 0 > bloque(tm+.01, v2)[1]
    assert bloque(tf+.01, v2)[1:] == (-v2, 0.0)
    energias_caida = [sum(energias(p, w, 0, 0)) for _, p, w in filas]
    energias_bloque = [sum(energias(0, 0, v, d))
                       for _, v, d in (bloque(t, v2) for t in np.linspace(0, tf+.01, 1000))]
    error = max(abs(e-energias_caida[0]) for e in energias_caida + energias_bloque)
    assert error < 3e-5
    return error


def verificar_video(ruta):
    """Comprueba formato, audio no silencioso y decodificación de las fases."""
    informe = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(ruta)]
    )
    datos = json.loads(informe)
    v, a = datos["streams"]
    assert (v["codec_name"], v["width"], v["height"]) == ("h264", 1080, 1920)
    assert (v["avg_frame_rate"], int(v["nb_frames"])) == ("30/1", 1350)
    assert a["codec_name"] == "aac" and float(datos["format"]["duration"]) == 45.0
    pcm = subprocess.check_output(
        ["ffmpeg", "-v", "error", "-i", str(ruta), "-map", "0:a:0", "-f", "s16le", "-"]
    )
    assert np.max(np.abs(np.frombuffer(pcm, dtype="<i2"))) > 500
    for t in (0, 5, 9.7, 11, 18, 23, 30, 34, 39, 43):
        cuadro = subprocess.check_output(
            ["ffmpeg", "-v", "error", "-ss", str(t), "-i", str(ruta),
             "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
        )
        assert len(cuadro) == 1080*1920*3
        im = Image.frombytes("RGB", (1080, 1920), cuadro)
        assert len(im.crop((54, 30, 202, 178)).getcolors(256) or [0]*257) > 100
        assert len(im.crop((390, 1830, 690, 1880)).getcolors(256) or [0]*257) > 20
    texto = (ruta.parents[1] / "resortes-pendulo-texto-publicacion.md").read_text()
    assert "BORRADOR" not in texto and "1767981624436913" not in texto
    assert all(cifra in texto for cifra in ("3,003", "0,475", "4,510"))
    assert len(texto.split("## X")[1].strip()) <= 280


if __name__ == "__main__":
    print(f"Error máximo de energía: {verificar_fisica():.9f} J")
    verificar_video(Path(__file__).resolve().parent / "video/resortes-pendulo-9x16-v100.mp4")
    print("Formato, fotogramas, audio y texto verificados.")
