# Natural Earth coastlines

Both maps use Natural Earth's [Land 1:110m](https://github.com/nvkelso/natural-earth-vector/blob/master/geojson/ne_110m_land.geojson). The original data are in the [public domain](https://www.naturalearthdata.com/about/terms-of-use/). Both conversions in this directory are also dedicated to the public domain.

- `coasts.json` stores exterior rings as longitude and latitude pairs in degrees, rounded to two decimal places. It omits lakes, borders and small features.
- `terrain.json` stores vertices and triangular faces derived from the same rings. Each half-degree band of latitude intersects the rings along its middle parallel. Interior intervals are split into spans of at most four degrees of longitude and projected onto the unit sphere, with north along Z and Greenwich toward −Y. This approximation is intended for views of the whole planet.
- To overlay a route in a view measured in degrees, call `world.world(0,0,360)` and then `route.route(0,0,1,[-58,-35,-43,-23],progress)`. Routes interpolate in the plane without correcting for geodesic distance. Split any route that crosses the antimeridian into two legs.

Both files work offline.

# Costas de Natural Earth

Los dos dibujos usan [Land 1:110m](https://github.com/nvkelso/natural-earth-vector/blob/master/geojson/ne_110m_land.geojson) de Natural Earth. Los datos originales son de [dominio público](https://www.naturalearthdata.com/about/terms-of-use/). Las dos conversiones de datos de esta carpeta también se ofrecen al dominio público.

- `coasts.json` guarda los anillos exteriores como pares de longitud y latitud en grados, redondeados a centésimas. Se omiten lagos, fronteras y accidentes menores.
- `terrain.json` guarda vértices y caras triangulares calculados sobre los mismos anillos. Cada franja de medio grado de latitud intersecta los anillos por su paralelo medio. Los intervalos interiores se dividen cada cuatro grados de longitud como máximo y se proyectan a la esfera unitaria con el norte en Z y Greenwich hacia −Y. Es una aproximación para vistas del planeta entero.
- Para superponer una ruta sobre el mapa, usá `mundo.mundo(0,0,360)` y `ruta.ruta(0,0,1,[-58,-35,-43,-23],avance)` en una vista en grados. El recorrido interpola sobre el plano, sin corrección de distancia geodésica. Dividí los recorridos que cruzan el antimeridiano en dos tramos.

Los archivos se leen localmente y no requieren conexión.
