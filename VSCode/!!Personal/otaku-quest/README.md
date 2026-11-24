# OTAKU QUEST JAPAN / オタクの旅

Portal de demostración independiente sobre la cultura pop japonesa. HTML5, CSS3 y JavaScript, sin framework ni instalación de paquetes. 11 páginas, 35 fichas, 8 categorías, 8 eventos, 13 guías, 4 itinerarios, 6 frases, 5 idiomas. Diseño responsive de inspiración arcade, manga editorial y cartelería japonesa. No vende productos ni entradas.

## Ejecutar en Windows

1. Extrae el ZIP.
2. Abre **la carpeta `otaku-quest`** (la que contiene `package.json`) en VS Code.
3. En PowerShell, ejecuta `npm.cmd start` (evita el bloqueo de npm.ps1). También puedes usar `node server.mjs` o `npm start` en Git Bash/CMD.
4. Abre http://localhost:8080.

Si el puerto 8080 está ocupado (por ejemplo, si sigue funcionando Nihon no Tabi), cierra ese servidor con Ctrl+C o usa PowerShell: `$env:PORT=8081; npm.cmd start` y abre http://localhost:8081. No hace falta `npm install`. Alternativamente, usa Live Server. Para que favoritos y ajustes se compartan entre páginas, usa el mismo origen HTTP y navegador.

## Estructura

- `index.html`: portada
- `explorar.html`: buscador general, filtros por zona y categoría
- `tiendas.html`: directorio de compras
- `ocio.html`: recreativas, museos, parques, cafés y peregrinaciones
- `eventos.html`: convenciones y calendario recurrente (no fechas confirmadas)
- `guias.html`: compra, autenticidad, transporte, aduanas y frases
- `rutas.html`: itinerarios orientativos
- `mapa.html`: Leaflet/OpenStreetMap y listado alternativo con enlaces de ubicación
- `mi-aventura.html`: favoritos, checklist y presupuesto persistentes en localStorage
- `lugar.html?id=akiba`: ficha dinámica; una por cada lugar
- `creditos.html`: atribuciones fotográficas y fuentes
- `assets/data.js`: datos editoriales y coordenadas aproximadas
- `assets/ui.js`: traducciones de interfaz y herramientas
- `assets/app.js`: navegación, plantillas y comportamiento
- `assets/style.css`: diseño responsive, animaciones y estados
- `server.mjs`: servidor HTTP local sin dependencias

## Idiomas

Español, English, 日本語, Français y 简体中文. Las traducciones se incluyen en código fuente, sin API de traducción. Nombres de marca, rótulos gráficos bilingües y frases japonesas conservan su forma original cuando procede. El idioma se conserva en URL y localStorage. Traducciones no revisadas por traductores profesionales.

## Fotografías y recursos externos

Las fotografías enlazadas son archivos reales de Wikimedia Commons; los autores y páginas de licencia están en Créditos. Algunas son fotos de archivo o representativas del barrio/temática, no del interior actual de cada tienda. Las tarjetas sin fotografía tienen un diseño tipográfico decorativo, no una fotografía simulada. No se han utilizado imágenes generadas por IA. Las fotos se cargan a través de Wikimedia; si falla la miniatura, se intenta el original. No ha sido posible descargar ni probar los archivos externos en el entorno de creación. Leaflet, OpenStreetMap y Google Fonts también requieren internet. El sitio conserva la navegación, el catálogo y los enlaces incluso sin esos recursos.

Fuentes de referencia: JNTO, GO TOKYO, Japan Cultural Expo y páginas de organizadores y establecimientos enlazadas. El catálogo no pretende cubrir todo Japón ni ser un servicio de información en tiempo real: coordenadas y tiempos de visita orientativos; verificar horarios, precios, entradas y disponibilidad en cada fuente oficial. No se proporcionan precios de venta ni fechas futuras sin confirmar.

## Verificación

Comprobada la sintaxis JS con Node. Renderizadas las 11 plantillas en los cinco idiomas (55 combinaciones) en Chromium usando HTML/CSS/JS local inyectado; comprobados búsqueda, favoritos, checklist, suma de presupuesto y menú móvil en ese entorno. La navegación HTTP directa, la persistencia real entre páginas y los recursos externos no se pudieron probar en Chromium por restricciones del entorno; las pruebas de almacenamiento usaron un sustituto local en memoria. No se ha probado con lectores de pantalla ni se ha hecho auditoría de accesibilidad completa.
