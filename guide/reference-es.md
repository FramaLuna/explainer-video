## Cómo se escribe un guion

`video tema.guion -revisa -hoja hoja.png` verifica el guion y muestra seis cuadros por escena. `video tema.guion -cuadros escena 0 4 6 fila.png` muestra seis cuadros de los primeros cuatro segundos de una escena. Las duraciones son estimaciones hasta que se graba la voz.

Podés poner `fondo: #121116` (agregá otro color para un degradado vertical), `paleta: #ffb454 #49bca4 #82aff0 #ee6379 #b59ce5`, `fuente: sans "Book.ttf"` y `titulo: 44 negrita centro acento` antes de la primera escena o debajo del encabezado de una escena para cambiar solo esa. Los cinco colores son `acento secundario azul alerta violeta` en piezas y dibujos. Para los neutros usá `tinta tenue panel fondo`. Guardá los archivos TTF u OTF junto al guion y elegí entre `sans mono negrita`. Omití la barra y el título o usá `titulo: 0` para ocultarlo.

Los cambios de parámetros duran 1,1 segundos por defecto. `durante 2` indica segundos. `hasta siguiente` usa la próxima marca del párrafo, `hasta fin` su final y `hasta rapido lineal` una marca concreta con velocidad constante. `hasta actualizar` sigue de fondo hasta el próximo cambio del parámetro o el final de la narración de la escena. `pausa 2` detiene esos cambios y espera dos segundos.

Empezá con el idioma de la narración. Omití `voz` para usar la voz configurada. Si te piden cambiarla, las voces integradas son `F1` a `F5` y `M1` a `M5`. Para portugués, por ejemplo, poné `idioma: pt` y escribí la narración y los rótulos en portugués. Podés mezclar las palabras del motor en español e inglés. Con `-lang es` pedís los mensajes en español.

Usá `video -voces` para ver las voces instaladas o `video -proba-voz M3 muestra.wav` para escuchar M3. Para otros modelos e idiomas, consultá [Cómo agregar una voz](voces.md).

Los 31 códigos de idioma de las voces incluidas son `ar bg cs da de el en es et fi fr hi hr hu id it ja ko lt lv nl pl pt ro ru sk sl sv tr uk vi`. Salvo en inglés y español, escribí en letras los números ambiguos de la narración.

```text
idioma: es

# gradiente | Bajar la montaña

La pendiente {sube}sube hacia la derecha. Si vamos en la dirección {baja}contraria, bajamos por la montaña.
    @ grafico g = x -3..3 y 0..9
    @sube curva f = g "x^2", punto p = f 2
        tangente t = p
    @baja p -> 0.5 durante 2
```

Cada escena empieza con `# nombre | título visible`. Un párrafo ocupa un renglón y sus acciones van debajo, con sangría. `@` solo dispara una acción al empezar el párrafo, `@sube` cuando se dice la palabra que sigue a `{sube}`. Sin `@`, la acción espera a que termine la anterior. La coma las hace simultáneas. `<x²|equis al cuadrado>` distingue lo que se ve de lo que se dice. Los números se leen solos. `//` inicia un comentario. Agregá pronunciaciones en `lexico.txt` junto al guion (`Kubernetes=kubernétes`). Las comunes están en `lexicon/es.txt` en la raíz de la skill.

### Dibujos: lo que quieras, moviéndose

```python
# codigo/sala.py
ancho = 24
luz = [[exp(-((y - 9 + x * 0.3) ** 2) / 6) for x in range(ancho)] for y in range(14)]   # afuera de dibuja corre una vez

def dibuja(avance=0, giro=0):            # esto corre en cada cuadro; los parámetros los mueve el guion
    vista(0, 24, 0, 14)                  # mis medidas, con y para arriba; entra entero sin deformarse
    mapa(0, 0, 24, 14, luz, colores=["noche", "naranja", "#ffe9b0"], hasta=avance)
    with grupo("lampara"), mueve(20, 11), gira(giro):
        circulo(0, 0, 0.6, color="#ffe9b0", brillo=30)
        flecha(0, 0, 0, -3, color="naranja", ancho=6)
    texto(12, 13.1, f"columna {int(avance)}", tam=34)
```

Guardá el dibujo en `codigo/sala.py` junto a este segundo guion.

```text
idioma: es

# luz | Luz en movimiento

La luz entra {entra}por la ventana y avanza columna por columna, hasta pasar por debajo de {lamp}la lámpara y hacer que gire.
    @ dibujo s = sala avance 0
    @entra s.avance -> 24 durante 4 lineal
    @lamp señala s.lampara, mientras s.giro -> 40 durante 3
```

- **En el guion:** `dibujo s = sala avance 0 nombre "Ana" tono verde valores 3 5 8 [lugar]` busca `codigo/sala.py` y después la biblioteca del motor (`video -biblioteca` dice qué hay). Un parámetro es un número, un texto, un color o una lista de números. `s.avance -> 24 durante 4 lineal` mueve uno; `s -> avance 3 giro 90`, varios; `mientras` delante lo deja de fondo. Usa todo su lugar; `pantalla` ocupa todo, atrás de lo demás. `señala marca acerca sigue atenua` aceptan `s.lampara`, un `grupo`. `s.celda -> 1, acerca s.celda` funciona aunque el grupo aparezca durante la acción. Un parámetro `entra` va solo de 0 a 1 al aparecer, y `sale` al irse. Para el movimiento continuo, usá la variable `tiempo` directamente dentro de `dibuja`. El motor ya cuenta los segundos desde que apareció el dibujo. No la declares como parámetro porque ocultarías el reloj.
- **Probá el dibujo** con `video codigo/sala.py -cuadros 0 4 6 fila.png avance 0 24 giro 0 40`. Son seis cuadros en cuatro segundos, con un inicio y un final por parámetro. `video -biblioteca barco` filtra por palabra y `video -biblioteca hoja.png` muestra todos. El comentario `# muestra: avance 0.7` elige la pose.
- **El lenguaje** acepta un subconjunto de Python con listas, diccionarios, conjuntos, comprensiones, métodos comunes, f-strings, `sorted`, `key=`, `*args`, llamadas con `*` y `**`, funciones anidadas, `nonlocal` y clases con `__init__` sin herencia. Las comprensiones se calculan completas. `sin`, `sqrt`, `pi`, `radians`, `exp`… están sueltas. `azar()` y `ruido(x, y, z)` dan siempre lo mismo. Cada cuadro sale solo de los parámetros y `tiempo`: lo que depende del paso anterior (una simulación) se calcula afuera, en una lista, y se muestra por su índice. `import otro as o`, `from otro import pared` y `from otro import *` buscan junto al dibujo y después en `library/`. Por ejemplo, `import barco` permite llamar `barco.barco(0,0,12)`. Sin paquetes externos. `lee("datos.csv")` y `lee_json("datos.json")` buscan igual. Por ejemplo, `costas = lee_json("costas.json")` lee los contornos de la biblioteca.
- **Formas:** `rect(x,y,w,h)` (x, y es la esquina de abajo a la izquierda; en `texto` y `formula`, el centro) `circulo(x,y,r)` `elipse(x,y,rx,ry)` `linea(x0,y0,x1,y1)` `flecha(…)` `arco(x,y,r,desde,hasta)` `sector(…)` `poligono(puntos)` `camino(puntos, cerrado, suave)` `svg(path,x,y,escala)` `curva(f,a,b)` `puntos(lista,r)` `segmentos(lista)` `mapa(x,y,w,h,matriz,colores,minimo,maximo,hasta,suave,numeros)` `imagen(x,y,w,h,archivo)` `texto(x,y,s,tam,alinea,fuente)` `texto_en(camino,s)` `formula(x,y,"\\frac{a}{b}",tam)`.
- **Aspecto**, en cualquiera: `color`, `borde`, `ancho`, `alfa`, `radio`, `raya`, `trazo` (0 a 1, cuánto se dibujó), `brillo`, `sombra`, `punta`. Las posiciones y dimensiones de las formas (incluidos `r` y `radio`, el de las esquinas) usan las unidades de `vista`. `ancho`, `tam`, `brillo` y `sombra` van en pixeles de 1080p. `mundo(0.5)` convierte media unidad a pixeles. Para que el texto siga legible al achicar una pieza, usá `tam=mundo(0.5,minimo=34)`. Un color es un nombre, `"#rrggbb"`, `mezcla(a,b,t)`, `rampa(t,colores)`, `hsl(h,s,l)`, `degrade(a,b,angulo)` o `radial(a,b)`.
- **Con `with`:** `mueve(x,y)` `gira(grados)` `escala(k)` `recorta(forma)` (por ejemplo, `with recorta(0,0,10,6): mapa(…)` limita el mapa a ese rectángulo) `opacidad(a)` `difumina(r)` `grupo("nombre")`.
- **Para animar:** `tramo(t,a,b)` (0 antes de a, 1 después de b: usalo para interpolar un evento), `suave(t)`, `rebota(t)`, `resorte(t)`, `vaiven(t)`, `entre(a,b,t)`, `morfa(forma_a,forma_b,t)`, `forma_texto("O",420)`.
- **3D:** `camara(giro,altura,lejos,mira,abertura,fondo,niebla)` con z para arriba. `giro=0` mira desde −y y `giro=90` desde +x. `abertura=0` ortográfica, fondo `"cielo"` o `"estudio"`, y `caja3(x,y,z,a,b,c)` `esfera3(x,y,z,r)` `cilindro3(x,y,z,r,h)` `cono3(…)` `toro3(x,y,z,R,r)` `tubo3(puntos,r)` `linea3` `flecha3(x0,y0,z0,x1,y1,z1)` `plano3` `cubos3([(x,y,z,color,alfa)…],lado)` `malla3(vertices,caras,colores)` `superficie3(f,x0,x1,y0,y1,colores)` `modelo3("pieza.obj")` `texto3(x,y,z,s)` `lampara3(x,y,z,color,potencia)`. Las posiciones son el centro. `piso3()` recibe sombras. Usá `material="metal|vidrio|mate|plastico|madera|agua"`, `with corta3("z",valor,color="naranja")` para ver el interior, `trazo` de 0 a 1 en líneas, flechas, `curva3(f,a,b)` y `vector3(x,y,z,desde=…)`, `ejes3(largo,paso)` numerados y `rejilla=True` en superficies. Además `alambre=True`, `emite`, `pulido`, y `with mueve3 gira3(grados,eje) escala3`. `proyecta3(x,y,z)` da el punto en las medidas de `vista`, para poner rótulos y flechas 2D encima.

Fijate en la biblioteca antes de dibujar algo común (engranajes, mapas, células, circuitos, personas, barcos, ondas): se usa como pieza (`dibujo g = globo avance 0`) o adentro del tuyo. `borde` sin `color` es solo el contorno. Varios dibujos pueden compartir la cuenta: ponela en `codigo/cuarto.py` y traela con `import cuarto`. Mejor un solo dibujo con parámetros que lo llevan de un estado a otro que varios dibujos que se reemplazan: así se ve de dónde sale cada cosa.

### Las piezas hechas: `clase nombre = datos [lugar] [color] [tamaño]`

- **Lugar:** `arriba izquierda centro derecha abajo` (si no, centro). En cada lugar hay una sola cosa: la nueva reemplaza a la vieja. `debajo` la suma abajo de la que ya está. No se combinan: abajo de lo que está a la izquierda es `izquierda debajo`. `limpia, tabla t = …` vacía la pantalla y empieza una página nueva; cada escena también.
- **Color:** `acento`, `secundario`, `alerta`, `naranja`, `verde`, `rosa`, `azul`, `violeta`, `tinta`, `tenue`. **Tamaño:** `chico grande enorme`.

El color también puede ser `"#rrggbb"`.

| Pieza | Ejemplo |
|---|---|
| texto | `texto t = "La *derivada* de x²" grande` (los asteriscos destacan) |
| lista | `lista l = "SIMD: ocho a la vez" "Hilos: cuatro"` muestra el primero; `sigue l` el próximo |
| formula | `formula d = "\frac{\dato{x^2}}{2}"` LaTeX; `\dato{} \cache{} \mal{} \memoria{} \hilo{} \tenue{}` pintan |
| codigo | `codigo c = archivo.py#parte` (carpeta `codigo/`, entre `#@ parte` y `#@ fin`) o `codigo c = "x = 1" "y = 2"` |
| tabla | `tabla t = nombre hp / ana 100 / bo 35`; partes: `t.hp`, `t.fila2`, `t.2.hp` |
| barras | `barras b = "C" 12 "Python" 900 unidad "ms"`; partes por nombre o número (`b.2`); `pinta b.1 mal` le da color a una. Con `carrera durante 6` crecen juntas, cada una a su velocidad: se ve cuánto tarda |
| diagrama | `diagrama d = a "Texto" -> b "Modelo" -> c "Salida"; a -> c` (`vertical`); partes: `d.a`, `d.a->b` |
| red | `red r = 3 5 2`; partes: `r.capa2`, `r.2.1` |
| tira (memoria) | `tira hp = "hp" 100 35 70` o `"celdas" x24`; partes: `hp.2`, desde el 1; `recorre hp 1..3 dato durante 2` pasa un cursor; `recorre hp 1..32 verde de 8`, de a ocho (varios a la vez, en tramos distintos, son hilos); `hp.3 -> 7` cambia una celda; `vuela a.3 b.5 [color]` lleva un valor a otra; `suma a.1 a.3 en b.2 7 [color]` lleva varios juntos a una celda, que pasa a valer 7; `visita hp 7 2 11` salta de una a otra; `ordena cliente monto` las ordena por la primera y las demás la siguen |
| cadena | `cadena c = 0 0 1 2 3` el padre de cada nodo; `salta c` (todos a su abuelo) · `camina c 4 [acortando]` sigue hasta la raíz |
| grilla | `grilla g = 24 8 "celdas" "pasos"`; partes `g.fila.columna`; `recorre g filas` o `recorre g bloques 6` (corridos una celda por fila); con números y brillo por celda, mejor `mapa` en un `dibujo` |
| imagen | `imagen i = foto.png`, solo para fotos y capturas de verdad |
| eje | `eje vida = 0..100 cada 20`; `franja f = vida 0..95`; `rango r = vida 0..100 "permitido"` |
| grafico | `grafico g = x -3..3 y -1..9` |
| en un gráfico | `curva f = g "x^2" "rótulo"` · `punto p = f 1` · `puntos d = g 1 1.2 / 2 1.9` · `tangente t = p` · `secante s = p q` · `area a = f 0..2 [partes 8]` |
| valor | `valor v = "pendiente: " pendiente p decimales 2`; también `x p`, `y p`, `area a`, `z bola`, `numero 12`. Se actualiza solo |
| espacio (3D) | `espacio e = x -3..3 y -3..3 z 0..6` (`sin-ejes`) |
| en un espacio | `superficie s = e "x^2+y^2" [alfa 0.8]` · `curva3 h = e "cos(t)" "sin(t)" "t/4" 0..12` · `vector v = e 1 1 2 [desde 0 0 0]` · `cubo`, `esfera`, `toro`, `cono` `c = e 0 0 1 tam 1` · `bola b = e 1 2 3` o sobre una superficie `bola b = s 2 1` · `camino c = s 2 1 pasos 40 ritmo 0.1` baja por donde más cae, y la bola que esté en ese lugar baja con él |

`de-a-uno` en tabla, barras o diagrama: aparece por partes con `sigue`; al principio se ve la primera, y en la tabla solo el encabezado. Cuentas: `+ - * / ^`, `2x`, `sin cos tan exp ln log sqrt abs min max tanh sigmoide relu`, `pi`, `e`.

### Lo que se pide

`x -> algo` cambia una cosa: `f -> "x^3"` (curva, superficie, fórmula, texto), `p -> 2`, `a -> 0..3`, `a -> partes 40`, `franja -> 0..95`, `t.2.hp -> 7`, `b -> 1 2 3`, `v -> 12`, `c -> archivo.py#parte` o `c -> "x = 1" "y = 2"` (un código). Las fórmulas mueven los símbolos que comparten, y los códigos, los renglones.

`señala x` (destello) · `marca x [color]` (un recuadro que queda, y se muda con otra `marca`) · `pinta x color` · `atenua x` y `aviva x`, que lo deshace · `subraya "texto"` · `foco c 2..3` (renglones de un código) · `pulso r` (una red) · `pulso d a b c` (un diagrama) · `gira e 90` · `mira e giro altura [zoom]` · `acerca x` / `aleja` · `sigue x` · `borra x` (saca los colores, la marca y el foco) · `saca x` · `limpia` · `espera 1` · `pausa 2` (pausa de lectura de hasta cuatro segundos, en gris en la hoja)

`señala marca pinta atenua aviva borra saca` aceptan partes, rangos y varias cosas: `pinta n.1..7 t.2.hp mal`. Todas aceptan `durante 3` al final. `mientras gira e 180 durante 10` sigue de fondo sin frenar lo demás.

### Lo que más falla

- **Una acción llega tarde:** separá las marcas, juntá acciones con coma o acortalas con `durante 0.5`.
- **La pantalla queda vacía:** `limpia` va con lo nuevo (`@marca limpia, texto …`), no antes. Empezá cada escena con algo en `@`.
- **No entra o se pisa:** menos cosas por página, `chico`, u otro lugar.
- **Una bola tapada en 3D:** `mira e giro altura` con más altura, o `alfa 0.7` en la superficie.

## Lo demás

- Opciones: `-alto 1080 -fps 60 -escena nombre -sin-voz -hilos 4`, y `-hojas carpeta` (una imagen por escena, con la pantalla después de cada acción). `-sin-voz` usa silencio para las grabaciones que faltan y conserva las existentes. Los `.srt` salen solos.
- El [motor](https://github.com/FramaLuna/explainer-video) es de código abierto, escrito en Flag. Si un dibujo necesita una función nueva, agregala ahí. En el repositorio, `DESIGN.md` explica el diseño, `src/build.sh` compila, `test.sh` prueba e `install.sh` actualiza la skill. Guardá los dibujos reutilizables en `library/`, con la descripción en inglés en el primer renglón, `# es:` en el segundo y `# muestra:` en el tercero.
- Supertonic 3 se baja la primera vez que grabás con una voz incluida (400 MB, `video -baja-voz`) y queda en `~/.cache/supertonic3`. Las fórmulas necesitan LaTeX (MiKTeX, MacTeX o TeX Live). Windows graba con Media Foundation y macOS 11 o posterior con AVFoundation. En Linux el paquete incluye un FFmpeg mínimo con su código fuente. No hace falta instalar un grabador. Con `-ffmpeg` podés elegir un FFmpeg instalado. Si falta algo, el programa dice qué instalar.
