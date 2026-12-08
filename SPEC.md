# SPEC — resortes-pendulo (prueba de choque: péndulo contra resorte)

## Fuente (solo interna, NO en vídeo ni texto de publicación)
- Autor original: Professor Of Tricks, Facebook reel
  `1767981624436913`, publicado 2026-10-01 01:49:38 CST.
  Datos crudos: `~/workspace/reel-1767981624436913-raw.json`.
- Verificación visual por navegador (17:39): unos 12 s, una
  ÚNICA imagen fija, sin animación ni cambio de fotograma. Es
  un diagrama técnico 2D: a la izquierda, un péndulo con pivote
  marcado A, varilla de longitud l etiquetada «1» y «masselos»
  (sin masa), una esfera negra de masa m1 en el extremo,
  separada de la vertical por el ángulo φ0, con una flecha de la
  gravedad g hacia abajo y una trayectoria punteada en arco
  hasta la posición vertical, bajo la cual está el punto B.
  Sobre una superficie horizontal está un bloque rectangular
  color salmón de masa m2, etiquetado «2», a una distancia x
  de B. A la derecha del bloque hay un resorte marcado c,
  apoyado contra una pared, con los puntos C y D y la compresión
  indicada como Δx. Abajo a la izquierda se lee μ = 0
  (superficie sin fricción).
- Movimiento y transferencia: NO hay movimiento real en el
  vídeo; el péndulo no oscila ni cae, el bloque no se desliza y
  el resorte no se comprime en pantalla. La transferencia solo
  está implícita: el péndulo caería, golpearía a m2 y este
  comprimiría el resorte, pasando de energía potencial
  gravitatoria a cinética y luego a energía potencial elástica.
- Fórmulas y cifras: NINGUNA fórmula ni valor numérico para
  las masas, la longitud, el ángulo o la constante del resorte.
  Solo símbolos y etiquetas: l, φ0, m1, m2, g, c, x, Δx, μ = 0,
  puntos A, B, C y D.
- Título en pantalla: «Crash Test» en naranja y «Pendulum Vs
  Spring: Absolute Destruction!» en azul oscuro. Sin narración;
  solo música (NIKO · vácuo, con licencia, NO reutilizar).
  Estilo: esquema de física/ingeniería, fondo blanco, líneas
  vino, bloque salmón, esfera negra.
- NO se solapa con pendulo-resorte (péndulo elástico, 3 mar):
  aquello es un péndulo cuya cuerda ES un resorte; esto es un
  péndulo que CAE y GOLPEA un bloque contra un resorte.

## Qué se construye
Réplica Reox Lab en Magi con Python: ANIMAR lo que el original
solo plantea en un diagrama fijo: el péndulo cae desde φ0,
golpea al bloque m2, el bloque se desliza sin fricción (μ = 0)
y comprime el resorte hasta Δx, con la energía pasando de
potencial gravitatoria a cinética y a elástica.

- Misma escena del diagrama: pivote A, varilla l, esfera m1,
  punto B, bloque m2 salmón a distancia x, resorte c contra la
  pared (C, D), μ = 0.
- Simulación real (no animación dibujada a mano): caída del
  péndulo, choque con m2, deslizamiento y compresión del
  resorte. Parámetros elegidos y registrados (m1, m2, l, φ0, c):
  el original no da cifras, así que se eligen valores
  redondos y se registran.
- Mostrar la transferencia de energía en vivo (barras o
  cifras): potencial gravitatoria → cinética → elástica, con
  el total constante (μ = 0, sin pérdidas por fricción).
- Reportar lo MEDIDO en nuestra corrida: velocidad de m1 al
  impacto, velocidad de m2 tras el choque, compresión máxima
  Δx del resorte y energía en cada fase.
- Sin narración genérica. Audio propio CC0 1.0 documentado
  (la música del original tiene licencia, no se reutiliza).
- Todo en español y unidades métricas (m, kg, J, s).
- Sin leyenda de crédito al autor original en vídeo ni texto.
  La fuente queda solo en este SPEC y en el README interno.

## Vídeo
- 45,0 s, 1080×1920, 30 fps, H.264 + AAC.
- Panel con el código Python COMPLETO al inicio
  (`choque.py`), con desplazamiento por el archivo real.
- Logo v2 circuito dorado visible en la cabecera.
- «Simulado con Python» abajo.
- Tarjeta de suscripción solo al final («Ciencia y tecnología
  sin humo» + @reoxlab).
- Fases: 0–10 s código; 10–14 s el diagrama y los símbolos;
  14–22 s cae el péndulo; 22–26 s el choque; 26–36 s el bloque
  comprime el resorte y rebota; 36–42 s resultados (energías y
  Δx); 42–45 s tarjeta.

## Máquina y cola
- Magi, Python. **Construye Codex (cuenta nueva gabbellence,
  Plus, sesión de rixuko)**.
- Lanzador: `~/workspace/resortes-pendulo-codex-launch.sh`
  (puerta: carga < 4, ningún `codex exec` corriendo, y vídeo
  anterior existente; espera máxima 6 h).
- Posición en cola Magi: 19.ª, detrás de rosa-venus.
  El build espera el vídeo de `rosa-venus`.
- Repos: Gitea privado `fpena/resortes-pendulo`, rama `dev`;
  GitHub público `reoxlab/resortes-pendulo`. Espejo tras verificar.

## Publicación
- Mié 10 mar 2027 19:00 CST, cinco redes: Facebook, Instagram,
  Threads, YouTube y X.
- Programar FB/YT/X el mié 10 feb 2027 19:00.
- Texto de publicación: `~/workspace/reoxlab/resortes-pendulo-texto-publicacion.md`
  (BORRADOR hasta medir).
- X: texto corto de 280 caracteres como máximo (el texto completo
  no cabe, verificado con el Matrix el 7 dic 2026); publicar por
  navegador del dispositivo, la nube da 403.

## Tests (10)
1. La simulación calcula la caída, el choque y la compresión
   (no es una animación dibujada a mano).
2. Parámetros m1, m2, l, φ0, c registrados en el README
   (el original no da cifras).
3. Velocidad de m1 al impacto medida.
4. Velocidad de m2 tras el choque medida.
5. Compresión máxima Δx del resorte medida.
6. Energía: potencial → cinética → elástica, con el total
   constante (μ = 0).
7. El bloque rebota tras la compresión máxima (el resorte
   devuelve la energía).
8. Vídeo 45,0 s, 1080×1920, 30 fps, con audio real.
9. Panel con código completo, logo v2 y «Simulado con Python»
   visibles en fotogramas leídos.
10. Texto de publicación actualizado con los medidos, sin
    BORRADOR y sin leyenda de crédito.
