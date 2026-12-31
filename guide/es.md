# Video explicativo

Hay dos cosas que importan. Comprobá lo que decís con la fuente, el código o una medición. Hacé que la idea ocurra en pantalla y que se pueda seguir incluso sin sonido.

## Rápido: cinco pasos

1. **Encontrá la dificultad.** ¿En qué se equivocaría esta persona si tuviera que adivinar el resultado? Elegí un caso concreto que muestre la sorpresa. Usá su proyecto si ayuda. Verificá el resultado y distinguí un modelo simplificado de una medición. Respetá el largo pedido. Calculá unas 150 palabras por minuto y dejá tiempo para mirar.
2. **Planeá antes de escribir.** Anotá para cada escena qué se pone en marcha y qué descubre quien mira. Elegí pocas ideas y llegá hasta el porqué. Si alcanza con acercarse o repetir el proceso cambiando una sola cosa, quedate con los mismos objetos. Elegí una estética acorde al tema. Las formas simples y sólidas sobre negro funcionan bien. Dale color a lo activo y dejá lo demás en segundo plano. Evitá el cartel que repite la voz.
3. **Probá la escena más difícil.** Trabajá en `$HOME/Videos/<tema>/<tema>.guion` con los dibujos en `codigo/` al lado, salvo que te pidan otra carpeta. Usá la ruta completa a `video` en la raíz de la skill (`video.exe` en Windows). Corré `video tema.guion -revisa`. Antes de grabar mirá tiras de movimiento de algunas escenas. Por ejemplo, `video tema.guion -revisa -cuadros escena 3 9 6 fila.png` muestra seis cuadros entre los segundos 3 y 9. ¿Se entiende qué se movió, de dónde salió y qué cambió? Ajustá y completá el resto.
4. **Grabá** con `video tema.guion tema.mp4 -hoja hoja.png`. Revisá los tiempos con la voz grabada. Mirá los avisos `!` y las pronunciaciones `?`. Corregí los problemas reales. Las sugerencias son opcionales y el programa no puede juzgar si se entiende la explicación.
5. **Mirá el resultado.** Revisá `hoja.png` y las hojas que sigan. Mirá los movimientos difíciles y escuchá si coinciden con la voz. Corregí y volvé a grabar si hace falta. La voz se reutiliza. Entregá el video incrustado, el enlace al `.mp4` y en Windows la ruta para pegar. Borrá las hojas temporales.

## Qué hace bueno a un video

Una escena es un proceso que se ve en marcha mientras la voz lo explica. Si el tema es abstracto, hacé correr el programa. Seguí los pedidos, los valores o la plata y mostrá cómo se acumula el tiempo o el costo. Bajá la velocidad, frená para que la persona anticipe qué va a pasar o repetí el caso. Una fila de cajitas que avanza un clic por frase sigue pareciendo una presentación.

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
