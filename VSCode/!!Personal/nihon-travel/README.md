# 日本の旅 · Nihon no Tabi

Portal turístico independiente de demostración sobre Japón. HTML5, CSS3, JavaScript, Leaflet y OpenStreetMap. No requiere compilación, base de datos, cuenta ni claves API.

## Cómo verlo (Windows, macOS, Linux)

1. Descomprime el ZIP y abre la carpeta `nihon-travel` en VS Code.
2. Abre una terminal en esa carpeta. Si tienes Node.js 18 o superior, ejecuta `npm start`. No necesitas `npm install`.
3. Abre **http://localhost:8080** en tu navegador. Mantén la terminal abierta; Ctrl+C detiene el servidor.

También funciona con la extensión Live Server de VS Code (abre `index.html` con Live Server), o con Python 3 mediante `python -m http.server 8080` desde la carpeta. Abrir directamente `index.html` puede funcionar, pero el comportamiento de localStorage con `file://` depende del navegador: se recomienda un servidor local.

## Contenido y funcionamiento

- 10 páginas HTML reales, incluyendo una plantilla de ficha que genera 15 páginas de destino distintas mediante el parámetro `id`.
- 8 regiones turísticas, 15 destinos, 27 puntos de interés geolocalizados, 5 itinerarios, 6 guías de transporte, 8 de información práctica y 8 experiencias culturales.
- 5 idiomas: español, inglés, japonés, francés y chino simplificado. Los textos están incluidos en el código y no dependen de un traductor automático ni de una API. Los nombres propios, la marca japonesa, las atribuciones y las etiquetas cartográficas de terceros conservan su forma original cuando corresponda.
- Selector de idioma persistente, filtro regional, buscador de destinos, mapa con marcadores y búsqueda, líneas esquemáticas de itinerarios, favoritos, checklist y calculadora de gastos en JPY. Los datos personales del planificador se guardan solo en localStorage del navegador; no se envían a ningún servidor.
- Diseño adaptable a escritorio y móvil, menú desplegable, navegación por teclado, indicadores de enfoque y compatibilidad con la preferencia de movimiento reducido.

## Archivos

- `index.html`: inicio.
- `destinos.html`, `destino.html`: catálogo y fichas.
- `experiencias.html`, `transporte.html`, `guia.html`: artículos temáticos.
- `itinerarios.html`, `mapa.html`, `mi-viaje.html`: herramientas de viaje.
- `acerca.html`: fuentes y créditos.
- `assets/content.js`: datos y traducciones. Cada cadena separada por `|` sigue el orden ES / EN / JA / FR / ZH.
- `assets/app.js`: renderizado, navegación, estado e interacciones.
- `assets/style.css`: diseño y adaptación responsive.
- `server.mjs`: servidor local, sin dependencias de npm.

## Dependencias externas y limitaciones

Las 10 fotografías son fotografías reales de Unsplash, no imágenes generadas por IA. El enlace de la obra original y autor se incluyen en el portal. Los destinos sin fotografía individual tienen una tarjeta tipográfica con kanji, no una foto inventada. No ha sido posible descargar ni probar los archivos remotos en el entorno de creación; se enlazan directamente al CDN de Unsplash. Necesitas internet para verlas. También se cargan desde internet las fuentes de Google Fonts y, en el mapa, Leaflet y los mosaicos de OpenStreetMap. Si Leaflet no está disponible, se ofrece un mapa incrustado y enlaces individuales de OpenStreetMap. Si no hay internet, el texto, navegación y herramientas locales siguen disponibles, pero no las imágenes o mapas externos.

La cartografía y su idioma dependen del proveedor externo; las líneas entre paradas son ilustrativas, no rutas navegables. Los tiempos de estancia y el presupuesto son sugerencias o cálculos basados en los importes introducidos por el usuario, no cotizaciones en directo. No es un sitio oficial ni un servicio de reserva. Verifica los requisitos de entrada, horarios, tarifas y condiciones con las fuentes oficiales antes de viajar. Las traducciones se han redactado para esta demostración, pero no han sido revisadas por traductores humanos nativos.

Fuentes de referencia: JNTO (japan.travel), portales turísticos locales, organismos oficiales y OpenStreetMap. Créditos de Unsplash y enlaces en `acerca.html`. Consulta las condiciones de cada servicio antes de desplegar el portal públicamente.

## Verificación

Se comprobó la sintaxis de los scripts, la existencia de las cinco variantes de cada campo y el renderizado de las diez vistas en los cinco idiomas en Chromium mediante contenido local. Las restricciones de red del entorno impidieron validar las imágenes, los mosaicos cartográficos y la navegación HTTP real; no se garantiza la disponibilidad de terceros.
