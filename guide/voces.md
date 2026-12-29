# Cómo agregar una voz

Antes de mandar la narración a un servicio en línea o de gastar plata, pedile permiso a la persona, incluso para una prueba. Al instalar una voz autorizás la ejecución de un programa con los permisos de tu cuenta. Revisá el programa y sus argumentos. Un guion que recibís puede elegir cualquier voz instalada. Para revisarlo usá `-revisa`. Para grabarlo con una voz local podés forzar `-voz M3`.

## Probá Piper en tu equipo

1. Instalá Piper en el entorno que prefieras. Bajá el modelo Lessac y su configuración de [Piper voices](https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_US/lessac/medium). Revisá la licencia del modelo.
2. Creá `~/.config/explainer-video/voices/` (en Windows, dentro de tu perfil de usuario). Guardá ahí `en_US-lessac-medium.onnx` y `en_US-lessac-medium.onnx.json`. Copiá [el ejemplo de Piper](../voices/piper.txt.example) como `piper.txt` en esa carpeta o escribí este archivo en UTF-8.

```text
about: Piper, Lessac (inglés de Estados Unidos)
languages: en
command: piper --model en_US-lessac-medium.onnx --input-file {text_file} --output-file {output}
```

3. Ejecutá `video -voces` y verificá la ruta y los idiomas. Probá `video -proba-voz piper muestra.wav "A quick sound check."` y escuchá el resultado. La muestra usa el texto tal cual lo escribiste. Elige el idioma de los mensajes si la voz lo admite y, si no, el primero de la lista. Para elegir entre inglés y español, poné `-lang en` o `-lang es` antes de `-proba-voz`.
4. Poné `idioma: en` y `voz: piper` en renglones separados antes de la primera escena. Ejecutá `video tema.guion -revisa` y después `video tema.guion tema.mp4`. Para cambiar la voz sin editar el guion, usá `video tema.guion tema.mp4 -voz piper`.

Ese comando vuelve a cargar el modelo en cada oración. Para algo más largo que una prueba, conviene cargarlo una sola vez. Copiá [piper_batch.py](../voices/piper_batch.py) junto a la definición y cambiá el comando. Usá el Python donde instalaste `piper-tts` (en Windows, `python` o su ruta completa). En nuestra prueba, 42 oraciones tardaron 12 segundos en vez de 74.

```text
command: python3 piper_batch.py en_US-lessac-medium.onnx {jobs}
```

Tiene prioridad la voz que pasás por línea de comandos. Le siguen la del guion, la variable `VIDEO_VOICE` y por último `M3`. Usá letras sin tildes del alfabeto inglés, dígitos, guiones y guiones bajos. El nombre no puede empezar con un guion. F1–F5 y M1–M5 siempre corresponden a Supertonic 3. Solo esas voces requieren bajar Supertonic (`video -baja-voz`). Con `VIDEO_VOICE_DIR` cambiás la carpeta del modelo y con `VIDEO_VOICE_CPU=1` forzás el uso de la CPU. Cuando faltan tres o más oraciones, el motor prueba DirectML en Windows, Metal en Mac con chip de Apple (macOS 14 o posterior) o Vulkan en Linux. Te indica qué dispositivo usó y, si falla la GPU, sigue con la CPU. En Mac la voz incluida requiere macOS 13.4 o posterior.

Para cambiar la carpeta de voces del usuario, asignale una ruta absoluta a `VIDEO_VOICES_DIR`. El motor busca primero ahí y después en `voices/` junto al ejecutable. Nunca busca junto al guion. Al listar voces o revisar un guion lee las definiciones sin ejecutar sus comandos.

## Formato del comando

Escribí un par `clave: valor` por renglón. Se ignoran los renglones vacíos y los que empiezan con `#` o `//`. Son obligatorios `languages` (códigos separados por espacios, como `en es cy pt-BR`) y `command`. El código tiene que coincidir con el del guion. Valen los mismos caracteres que en el nombre de la voz. Son opcionales `about` (descripción), `parallel` (de 1 a 32 procesos, por defecto 1) y `secrets` (**nombres** de variables de entorno separados por espacios cuyos valores hay que ocultar en los mensajes de error).

El programa se ejecuta directamente desde la carpeta de la definición. Usá una ruta absoluta, una relativa que empiece con `./` o un nombre que esté en PATH. Las comillas simples o dobles agrupan argumentos. Las barras invertidas se conservan. No interviene un intérprete de comandos ni se expanden variables, tuberías ni redirecciones. El nombre del programa es fijo. El motor primero separa los argumentos y después reemplaza estas marcas dentro de cada uno.

| Marca | Valor |
|---|---|
| `{output}` | Ruta absoluta donde el programa tiene que escribir un WAV |
| `{language}` | Código de idioma de la narración |
| `{text_file}` | Ruta del archivo con la oración en UTF-8 |
| `{text}` | Oración en un argumento, visible en la lista de procesos y sujeta al límite de largo del sistema |
| `{jobs}` | Ruta de un archivo JSON Lines en UTF-8 con todas las oraciones pendientes |

Para grabar de a una oración, usá `{output}`. Si omitís las dos marcas de texto, el programa recibe UTF-8 por la entrada estándar hasta el fin del archivo. Para textos largos o privados preferí esa opción o un archivo. Antes de grabar el guion, el motor aplica el diccionario de pronunciación y lee los números en inglés y español.

Si el modelo tarda en cargar, usá `command: python3 lote.py {jobs}`. El motor hace una sola llamada. Omití `{output}`, `{text}` y `{text_file}`. Leé cada renglón como JSON y escribí un WAV en cada ruta indicada antes de terminar.

```json
{"text":"Hola, mundo.","language":"es","output":"/tmp/ejemplo/0.wav"}
{"text":"Otra oración.","language":"es","output":"/tmp/ejemplo/1.wav"}
```

## Ejemplos por HTTP

Copiá [speech.py](../voices/speech.py) y uno de los ejemplos, [openai.txt.example](../voices/openai.txt.example) o [elevenlabs.txt.example](../voices/elevenlabs.txt.example), a tu carpeta de voces. Quitale el sufijo `.example`. Los dos usan Python 3 con su biblioteca estándar. En Windows cambiá `python3` por `python` o por la ruta completa a Python. Ajustá la URL base, el modelo, la voz y los idiomas. El [servicio compatible con OpenAI](https://platform.openai.com/docs/api-reference/audio/createSpeech) tiene que devolver WAV. Para [ElevenLabs](https://elevenlabs.io/docs/api-reference/text-to-speech/convert/) necesitás acceso a PCM de 24 kHz.

Pasá `OPENAI_API_KEY` o `ELEVENLABS_API_KEY` solo por el entorno. Si usás un servidor local sin autenticación, quitá `OPENAI_API_KEY` del entorno. El programa envía la clave configurada al servidor que elijas. Fuera de localhost usá HTTPS. Nunca pongas claves en archivos, argumentos, direcciones, mensajes de error ni en la caché. Verificá que tus programas tampoco las impriman.

## Si algo falla

- Si no encuentra el programa, revisá PATH o poné la ruta absoluta entre comillas. Las rutas relativas de modelos y programas parten de la carpeta de la definición.
- El programa tiene que salir con código cero y escribir un WAV RIFF con sonido, mono o estéreo, PCM de 16, 24 o 32 bits o flotante de 32 o 64 bits. Si genera MP3, convertilo primero. Revisá la oración, el código de salida y las últimas líneas de error.
- El motor recorta silencios, ajusta el volumen y convierte el audio a mono de 44,1 kHz. Guarda cada oración terminada en `cache/voice/` junto al guion. Si cambiás la definición, la voz, el idioma o el texto hablado, vuelve a grabar lo que cambió. Si reemplazás un modelo sin cambiar la ruta, modificá un comentario de la definición. Después de cambiar de voz, revisá de nuevo la sincronización.
