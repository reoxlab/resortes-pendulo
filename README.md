# Péndulo contra resorte

Un péndulo de varilla sin masa se suelta desde el reposo. Al pasar por B, la esfera choca horizontalmente con el bloque. Se supone un choque elástico instantáneo y se toma B como referencia de energía potencial gravitatoria. El bloque recorre 0,30 m sobre una superficie sin fricción antes de tocar el resorte. Se sigue el rebote hasta que el bloque abandona el resorte y antes de un segundo encuentro con la esfera.

## Parámetros

| Símbolo | Valor | Magnitud |
| --- | ---: | --- |
| m₁ | 1,00 kg | Masa de la esfera |
| m₂ | 1,00 kg | Masa del bloque |
| ℓ | 1,00 m | Longitud de la varilla |
| φ₀ | 1,00 rad | Ángulo inicial respecto de la vertical |
| c | 40,0 N/m | Constante del resorte |
| g | 9,81 m/s² | Aceleración gravitatoria |
| μ | 0 | Coeficiente de fricción |
| x | 0,101 m | Distancia horizontal de B a la cara de impacto, igual al radio dibujado de la esfera |

Durante la caída se integra la ecuación del péndulo por punto medio explícito con paso de 1 ms. El tiempo de llegada a B se interpola entre los dos estados que encierran el cruce. Se aplican conservación del momento horizontal y de la energía cinética en el choque. Durante el contacto con el resorte se usa la solución del oscilador armónico, desde la longitud natural hasta que vuelve a ella. Los tiempos físicos se ralentizan por fase en el vídeo.

## Resultados de la corrida

Se midió un tiempo de caída de 0,534784 s y una rapidez de impacto de 3,003208 m/s. El bloque salió con 3,003208 m/s, la esfera quedó en reposo y la compresión máxima fue de 0,474849 m. La tabla recoge las energías en los instantes que delimitan la transferencia.

| Instante | Potencial gravitatoria (J) | Cinética de m₁ (J) | Cinética de m₂ (J) | Elástica (J) |
| --- | ---: | ---: | ---: | ---: |
| Liberación | 4,509634 | 0 | 0 | 0 |
| Antes del choque | 0 | 4,509628 | 0 | 0 |
| Después del choque | 0 | 0 | 4,509628 | 0 |
| Compresión máxima | 0 | 0 | 0 | 4,509628 |
| Salida del resorte | 0 | 0 | 4,509628 | 0 |

El bloque sale del resorte hacia la izquierda a 3,003208 m/s. Se valida la rapidez de impacto contra el balance de energía a partir de la altura inicial, y se verifica un error máximo de energía inferior a 0,00003 J en la integración. La diferencia residual se debe al método numérico y a la interpolación.

## Reproducción

Se requiere Python 3 con NumPy y Pillow, FFmpeg con libx264 y las fuentes Lato y DejaVu Sans Mono. El vídeo se escribe en `video/resortes-pendulo-9x16-v100.mp4`.

```sh
python3 choque.py
python3 render.py
python3 verificar.py
```

La pista se sintetiza en `render.py` mediante tonos y envolventes. Se distribuye bajo [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/).
