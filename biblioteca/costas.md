# Costas de Natural Earth

Los dos dibujos usan [Land 1:110m](https://github.com/nvkelso/natural-earth-vector/blob/master/geojson/ne_110m_land.geojson) de Natural Earth. Los datos originales son de [dominio público](https://www.naturalearthdata.com/about/terms-of-use/). Las dos conversiones de datos de esta carpeta también se ofrecen al dominio público.

- `costas.json` guarda los anillos exteriores como pares de longitud y latitud en grados, redondeados a centésimas. Se omiten lagos, fronteras y accidentes menores.
- `relieve.json` guarda vértices y caras triangulares calculados sobre los mismos anillos. Cada franja de medio grado de latitud intersecta los anillos por su paralelo medio. Los intervalos interiores se dividen cada cuatro grados de longitud como máximo y se proyectan a la esfera unitaria con el norte en Z y Greenwich hacia −Y. Es una aproximación para vistas del planeta entero.
- Para superponer una ruta sobre el mapa, usá `mundo.mundo(0,0,360)` y `ruta.ruta(0,0,1,[-58,-35,-43,-23],avance)` en una vista en grados. El recorrido interpola sobre el plano, sin corrección de distancia geodésica. Dividí los recorridos que cruzan el antimeridiano en dos tramos.

Los archivos se leen localmente y no requieren conexión.
