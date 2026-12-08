"""Péndulo rígido y choque elástico unidimensional. Unidades SI."""
from math import cos, pi, sin, sqrt

m1, m2 = 1.0, 1.0
l, phi0, g, c = 1.0, 1.0, 9.81, 40.0
paso, hueco = 0.001, 0.30


def caida():
    """Integra sin argumentos; devuelve (s, rad, rad/s) hasta B.
    Se usa punto medio y se interpola el cruce por la vertical.
    """
    filas = [(0.0, -phi0, 0.0)]
    while filas[-1][1] < 0:
        t, phi, w = filas[-1]
        angulo = phi + paso * (w - paso * g * sin(phi) / (2*l))
        velocidad = w - paso * g * sin(phi + paso*w/2) / l
        f = min(1.0, -phi / (angulo - phi)) if angulo > 0 else 1.0
        filas.append((t + f*paso, min(0.0, angulo), w + f*(velocidad-w)))
    return filas


def choque(u):
    """Devuelve velocidades de m1 y m2 en m/s para incidencia u en m/s.
    El contacto se produce en B y el bloque parte del reposo.
    """
    return (m1-m2)*u/(m1+m2), 2*m1*u/(m1+m2)


def bloque(t, v):
    """Devuelve recorrido, velocidad y compresión (m, m/s, m).
    t está en segundos desde el choque y v en m/s. El contacto
    con el resorte termina en el primer retorno a su longitud natural.
    """
    omega = sqrt(c/m2)
    contacto = t - hueco/v
    if contacto <= 0:
        return v*t, v, 0.0
    if contacto < pi/omega:
        d = v*sin(omega*contacto)/omega
        return hueco+d, v*cos(omega*contacto), d
    return hueco - v*(contacto-pi/omega), -v, 0.0


def energias(phi, w, v, d):
    """Devuelve Ug, K1, K2 y Ue en J a partir de rad, rad/s, m/s y m.
    Se toma el punto B como referencia de potencial gravitatoria.
    """
    return m1*g*l*(1-cos(phi)), m1*(l*w)**2/2, m2*v*v/2, c*d*d/2


if __name__ == "__main__":
    tiempo, _, w = caida()[-1]
    v1, v2 = choque(l*w)
    tc = hueco/v2 + pi/(2*sqrt(c/m2))
    _, _, dx = bloque(tc, v2)
    print(f"t={tiempo:.6f} s, impacto={l*w:.6f} m/s")
    print(f"salida m1={v1:.6f}, m2={v2:.6f} m/s, Δx={dx:.6f} m")
    print(f"Ug={energias(phi0,0,0,0)[0]:.6f} J, Ue={c*dx*dx/2:.6f} J")
