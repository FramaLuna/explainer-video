# Video explicativo

## Primero armá lo que se va a ver

Antes de narrar, hacé un experimento que valga la pena mirar. ¿Qué podría predecir mal la persona? Verificá la respuesta con código, mediciones o una fuente. Ilustrar párrafos produce diapositivas.

1. **Simulá** el programa o proceso. Seguí pedidos, valores y costos. Conservá el fondo negro salvo que te pidan otro. Evitá repetir una barra de título. Trabajá en `$HOME/Videos/<tema>/codigo/` salvo otra indicación. Usá la ruta completa a `video` de la skill (`video.exe` en Windows).
2. **Miralo sin sonido** con `video codigo/flujo.py -cuadros 0 6 12 fila.png t 0 6`. Mejoralo hasta que se entiendan la causa y el efecto. Exigí esa calidad en cada experimento.
3. **Cambiá una cosa y repetí.** Un video largo merece proporcionalmente más trabajo. Antes que agregar una placa, recortá un tema. Recién ahora escribí `tema.guion` contando qué pasó y dónde mirar después.
4. **Revisá** cada fila de `video tema.guion -revisa -hoja hoja.png`. Rojo significa quietud. Para grabar, las escenas de ocho segundos o más necesitan 45 % de movimiento de los propios objetos, sin largos congelamientos ni ráfagas repetidas. Mover la cámara o un indicador no alcanza. Resolvé cada bloqueo. Las sugerencias son opcionales.
5. **Grabá** con `video tema.guion tema.mp4 -hoja hoja.png`. Mirá todas las hojas sin sonido. Anotá qué se entiende de cada escena. Identificá la más floja, rehacela y grabá de nuevo. Volvé a mirar y revisá sincronización, pronunciación y legibilidad antes de entregar. Incrustá el MP4, enlazalo, incluí la ruta para pegar en Windows y borrá las hojas temporales.

Acá el primer envío tarda y demora a los demás. Simulá una vez en `codigo/flujo.py`. El reloj reproduce los eventos.

```python
events = []
clock = 0
for value, cost in [(8, 4), (5, 1), (3, 1)]:
    events.append((clock, clock + cost, value))
    clock += cost

def dibuja(t=0):
    vista(0, 16, 0, 9)
    for a, b, value in events:
        u = tramo(t, a, b)
        color = "acento" if a == 0 else "secundario"
        x = entre(2, 14, u)
        y = 7 - (8 - value) * 0.8
        rect(x-0.7, y-0.7, 1.4, 1.4, color=color, radio=0.2)
        texto(x, y, str(value), color="negro", tam=58)
        rect(2+2*a, 1, 2*(b-a)*u, 0.6, color=color)
```

```text
idioma: es
# envio
El primer valor tarda cuatro pulsos en llegar. {rapido}Los dos que siguen tardan apenas un pulso cada uno.
    @ dibujo g = flujo, g.t -> 4
    @rapido g.t -> 6
```

Cada parámetro sigue hasta su próximo cambio, incluso entre párrafos y pausas. La velocidad cambia de a poco. El último tramo termina con la voz de la escena. Para frenar antes usá `hasta rapido`, `hasta siguiente` (próxima marca de este párrafo), `hasta fin` (fin del párrafo) o `durante 2` (segundos). Agregá `lineal` para mantener la velocidad constante.

Abrí la [referencia](reference-es.md) cuando necesites sintaxis, estilos, dibujos de biblioteca, 3D, voces o soluciones a problemas. En [caché](../examples/cache/) hay una simulación más larga.
