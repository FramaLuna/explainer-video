# Hacia dónde va el motor: poder animar cualquier cosa

`video` lee un `.guion` (lo que se dice y qué se ve) y hace el video narrado. `SKILL.md` es lo que lee una IA para usarlo. Está escrito en Flag, sin Python ni FFmpeg. Con piezas fijas (tablas, gráficos, diagramas) solo se puede mostrar lo previsto. Cuando el tema es otro (la luz que entra en una sala, un motor, una célula, un mapa) se termina en cajitas con flechas o en fotos que se van pasando. El motor existe para que eso no pase, con ningún tema.

**La idea:** la pieza `dibujo`, que es un programita. Se escribe como Python, porque una IA ya lo sabe y no gasta tokens en aprender nada. Dibuja un cuadro a partir de unos parámetros; el guion anima los parámetros al ritmo de la voz, y todo lo demás se mueve solo.

```python
# codigo/sala.py
N = 24
luz = [[0] * N for i in range(14)]        # esto corre una sola vez: acá van las simulaciones
for x in range(1, N):
    for y in range(14):
        luz[y][x] = (luz[y][x-1] + luz[max(y-1, 0)][x-1]) / 2

def dibuja(avance=0, giro=0):             # esto corre en cada cuadro
    vista(0, 24, 0, 14)                   # mis medidas; entra entero, sin deformarse, con y para arriba
    mapa(0, 0, 24, 14, luz, colores=["noche", "naranja", "#ffe9b0"], hasta=avance)
    rect(0, 0, 0.5, 14, color="tenue")
    with grupo("baldosa"):                # tiene nombre: el guion la puede señalar
        rect(12, 0, 1, 0.4, color="verde")
    with mueve(18, 10), gira(giro):
        flecha(0, 0, 3, 0, color="naranja", ancho=6, brillo=12)
    texto(avance, 13, "capa " + str(int(avance)), tam=34)
```

```
La luz entra {entra}por la ventana y avanza {capa}capa por capa, hasta tocar {bald}la baldosa.
    @ dibujo s = sala
    @capa s.avance -> 24 durante 4
        mientras s.giro -> 90 durante 8
    @bald señala s.baldosa
```

## En el guion

- `dibujo s = sala avance 0 giro 30 nombre "Ana" tono verde valores 3 5 8`. Busca `codigo/sala.py` al lado del guion y, si no está, `biblioteca/sala.py` al lado de `video`. Los pares son los parámetros de `dibuja`; lo que no se dice usa el valor por defecto. Un parámetro es un número, un texto entre comillas, un color, o una lista de números (varios seguidos).
- Lleva lugar y tamaño como las demás piezas, y usa todo el hueco que haya. `pantalla` como lugar: ocupa la pantalla entera, atrás de lo demás.
- `s.avance -> 24 durante 4` anima uno; `s -> avance 3 giro 90 durante 2`, varios. Los números y las listas se interpolan, los colores se mezclan, los textos cambian. `mientras` delante lo deja de fondo. `lineal` al final: sin acelerar ni frenar.
- `señala`, `marca`, `acerca`, `sigue` y `atenua` aceptan `s.grupo`.
- Si `dibuja` tiene un parámetro `entra`, el motor lo lleva de 0 a 1 cuando aparece, en vez del fundido; con `sale`, igual al irse.
- `tiempo` es una variable: los segundos desde que apareció. Sirve para lo que se mueve siempre (olas, brillo, engranajes).

## El lenguaje: un subconjunto de Python

Números, textos (con f-strings simples `f"{x:.1f}"`), `True/False/None`, listas, tuplas, diccionarios, índices y rebanadas, listas por comprensión, `if/elif/else` y su forma en línea, `for … in` (rangos, listas, `enumerate`, `zip`, diccionarios), `while`, `break/continue`, `def` con valores por defecto y argumentos por nombre, funciones como valores, `lambda`, `return`, asignación múltiple y con `+=`, `with`, `global` solo al preparar, `import archivo` de otro `.py` de `codigo/` o de `biblioteca/`. Sin clases, excepciones ni la biblioteca de Python; lo usual de `math` y `random` está suelto, y `import math` se acepta (`math.sin`). Comentarios y docstrings, como siempre.

Reglas:
- Lo de afuera de `dibuja` corre una vez y queda congelado: cambiarlo desde `dibuja` es un error. Así cada cuadro sale solo de sus parámetros y `tiempo`, y los hilos dibujan cuadros distintos a la vez.
- `azar()` es siempre igual entre corridas y entre cuadros (con semilla). `ruido(x, y, z)` es suave.
- Los errores van en castellano, con archivo y renglón, y dicen qué se esperaba. Una IA lo tiene que poder arreglar sin abrir el código del motor. Si escribió algo de Python que no hay, el error dice con qué se hace acá.
- Un programa que no termina se corta con un error que nombra el renglón.
- Es rápido: un cuadro con 5.000 rectángulos y unas 20 cuentas por cada uno baja de 10 ms por hilo.

## Lo que se dibuja en 2D

Medidas del dibujo (`vista`); `ancho` de trazo y `tam` de letra, en pixeles de 1080p, para que el estilo sea parejo; `mundo(0.5)` da los pixeles que mide 0.5 del dibujo.

- **Formas:** `rect(x, y, w, h)`, `circulo(x, y, r)`, `elipse(x, y, rx, ry)`, `linea(x0, y0, x1, y1)`, `flecha(...)`, `arco(x, y, r, desde, hasta)`, `sector(...)`, `poligono(puntos)`, `camino(puntos, cerrado=False, suave=False)`, `svg("M 0 0 L …", x, y, escala)`, `curva(f, a, b)`, `puntos(lista, r)`.
- **Datos:** `mapa(x, y, w, h, matriz, colores=…, minimo, maximo, hasta, suave=False)`, rápido con matrices grandes; `lee("datos.csv")`, `lee_json(...)`.
- **Letras:** `texto(x, y, s, tam=36, alinea="centro", fuente="sans|mono|negrita")`, `formula(x, y, "\\frac{a}{b}", tam)`, `texto_en(camino, s)`.
- **Imagen:** `imagen(x, y, w, h, "foto.png")`.
- **Aspecto**, en cualquiera: `color` (relleno, o el trazo de una línea), `borde`, `ancho`, `alfa`, `radio` (esquinas, en unidades de `vista`), `raya`, `trazo` (de 0 a 1: cuánto se dibujó), `brillo` (resplandor), `sombra`. Un color es un nombre del motor, `"#rrggbb"`, `rgb(...)`, `hsl(...)`, `mezcla(a, b, t)`, `rampa(t, colores)`, `degrade(a, b, angulo)` o `radial(a, b)`.
- **Con `with`:** `mueve(x, y)`, `gira(grados, x, y)`, `escala(k)` o `(kx, ky)`, `recorta(...)`, `opacidad(a)`, `difumina(r)`, `grupo("nombre")`.
- **Para animar:** `suave(t)`, `tramo(t, a, b)` (0 antes de a, 1 después de b, suave en el medio), `rebota(t)`, `resorte(t)`, `vaiven(t)`, `entre(a, b, t)` (números, listas, puntos), `morfa(forma_a, forma_b, t)`.

## Lo que se dibuja en 3D

En el mismo programa y con las mismas reglas de aspecto. Primero `camara(giro=30, altura=25, lejos=10, mira=(0, 0, 0), abertura=35)`, con z para arriba.

- `caja3(x, y, z, a, b, c)`, `esfera3`, `cilindro3`, `cono3`, `toro3`, `tubo3(puntos, r)`, `linea3`, `flecha3`, `plano3`, `malla3(vertices, caras, colores)`, `superficie3(f, x0, x1, y0, y1)`, `cubos3(lista)` (miles, de una vez), `texto3` (siempre mira a la cámara), `modelo3("pieza.obj")`, `lampara3(x, y, z, color)`.
- Aspecto: `color`, `alfa`, `alambre=True`, `emite`, `pulido`. Sombras, bordes suaves, transparencias en buen orden.
- `with mueve3(...)`, `gira3(grados, eje)`, `escala3(...)`. `proyecta3(x, y, z)` da el punto en 2D, para poner rótulos y flechas encima.

## Cómo es bueno

- **General antes que completo.** Si algo se puede hacer con lo que hay en tres renglones, no necesita una función nueva.
- **Lindo sin pedirlo:** los valores por defecto tienen que quedar bien sobre el fondo oscuro, con la paleta y las letras del motor.
- **La IA no ve:** lo que está mal lo tiene que decir `-revisa`, al instante, con renglón y con la solución.
- **Rápido:** diez minutos de video en uno o dos minutos.
- Lo que ya anda tiene que seguir igual: los guiones de `ejemplos/` y `src/prueba/` dan 0 avisos nuevos y las mismas imágenes.

## El código

[Flag](https://github.com/FramaLuna/flag-lang) 0.9.0; `src/compila.sh` deja `video`, `librerias.sh` baja lo que usa y `prueba.sh` lo prueba. El compilador muestra un error por vez. Nombres y comentarios en castellano, cortos, en el estilo de los archivos que hay. Nada de dependencias nuevas que haya que instalar.

| Archivo | Qué hace |
|---|---|
| `lienzo.flg` | relleno 2D con cobertura exacta, y el paso a NV12 |
| `escena.flg` | figuras, animaciones y el pintor (uno por hilo) |
| `espacio.flg` | el 3D de hoy, en el procesador |
| `guion.flg` | leer el guion, ubicar las piezas en la página, armar la escena y revisarla |
| `piezas.flg` | cada pieza (`mide`, `crea`) y cada verbo (`hace`) |
| `letras.flg`, `tex.flg`, `cuentas.flg` | letras, fórmulas, cuentas |
| `voz.flg`, `ort.flg` | la voz, con ONNX Runtime |
| `mp4.flg`, `mp4_windows.flg` | el video: Media Foundation en Windows, ffmpeg en Linux y Mac |
| `maquina.flg` | el lenguaje de los dibujos: lector, compilador y máquina |
| `dibujo.flg`, `dibujo2.flg`, `dibujo3.flg` | la pieza `dibujo` y lo que se puede llamar desde un programa |
| `trazos.flg` | el pintor 2D de los dibujos |
| `mundo3.flg`, `wgpu.flg` | el 3D: Direct3D 11 en Windows; Vulkan o Metal, con wgpu, en Linux y Mac |
| `main.flg` | la línea de comandos |
