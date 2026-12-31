# Video explicativo

## Primero armá lo que se va a ver

Escribir párrafos y después ilustrar cada uno es la receta para hacer diapositivas. Empezá por algo que la persona podría predecir mal. Verificá la respuesta con una fuente, el código o una medición.

1. **Armá un modelo que funcione antes de escribir la narración.** Si podés, usá los datos o el programa de la persona. Simulá lo que pasa. Seguí los pedidos, los valores que cambian de manos y el costo que se acumula. Elegí una estética que destaque lo activo. Trabajá en `$HOME/Videos/<tema>/codigo/` salvo que te pidan otra carpeta. Usá la ruta completa a `video` en la raíz de la skill (`video.exe` en Windows).
2. **Miralo sin sonido.** Probá `video codigo/flujo.py -cuadros 0 6 12 fila.png t 0 6`. ¿Se entiende qué pasó y por qué? Mejorá el modelo hasta que se entienda. Un reloj que avanza un paso por párrafo y espera después de cada gesto sigue siendo una presentación.
3. **Hacé experimentos con ese mismo modelo.** Anticipá el resultado, cambiá una cosa, acercate y repetí. Un video más largo pide más experimentos. Recién ahora escribí `tema.guion`. Comentá lo que acaba de pasar y dónde mirar después. Evitá las placas numeradas y los carteles que repiten la voz.
4. **Revisá los tiempos** con `video tema.guion -revisa -hoja hoja.png`. Cada fila muestra una escena. El rojo indica quietud y el verde, movimiento. Mirá todas las hojas. Donde domina el rojo, mostrá el trabajo que falta. Corregí las escenas congeladas antes de grabar. Las sugerencias son opcionales.
5. **Grabá** con `video tema.guion tema.mp4 -hoja hoja.png`. Volvé a mirar con la voz grabada. Revisá sincronización, pronunciación y legibilidad. Corregí y grabá de nuevo. Entregá el video incrustado, el enlace al MP4 y en Windows la ruta para pegar. Borrá las hojas temporales.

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
