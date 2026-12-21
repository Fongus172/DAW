# Sonic Desktop

Mascota para Windows 10 y 11. El escritorio sigue siendo el tuyo. La aplicación dibuja únicamente el personaje en una ventana transparente de primer plano.

## Primer arranque

1. Instala [Python 3.12 para Windows](https://www.python.org/downloads/windows/) de 64 bits con el lanzador de Python o la opción de añadir Python al PATH.
2. Extrae todo el ZIP en una carpeta con permisos de escritura. Abre en VS Code la carpeta que contiene main.py y .vscode.
3. Haz doble clic en Iniciar.cmd desde el Explorador o ejecuta `.\Iniciar.cmd` en la terminal de PowerShell. La primera ejecución necesita Internet para crear el entorno local .venv e instalar las dependencias de requirements.txt. La ventana de la consola se cierra al lanzar la mascota.
4. Si quieres depurar, cierra la mascota desde su menú, instala las extensiones Python y Python Debugger de Microsoft en VS Code y pulsa F5. Cada ejecución abre otra mascota.

Si tienes varias versiones de Python, puedes crear el entorno tú mismo antes de ejecutar el lanzador con `py -3.12 -m venv .venv`. Si mueves el proyecto, vuelve a crear .venv en la nueva ubicación.

## Controles

| Gesto | Resultado |
| --- | --- |
| Clic izquierdo | Salta si está en el suelo. |
| Arrastrar y soltar | Se queda colgado mientras lo llevas y cae al soltarlo. |
| Clic derecho sobre Sonic o su icono junto al reloj | Abre acciones, pausa, tamaño y salida. |
| Dejar pasar los clics | Puedes pulsar lo que haya detrás de Sonic. Desmarca la opción desde el icono de la bandeja, que puede estar oculto bajo la flecha. |
| Salir | Cierra el programa por completo. |

Los gestos de movimiento reanudan la mascota si está pausada. Espera al aterrizaje para pedir otra acción. El tamaño se guarda entre sesiones. El modo de dejar pasar los clics solo aparece si Qt detecta la bandeja y se desactiva al reiniciar.

## Cómo funciona

- **motion.py** calcula desplazamiento, decisiones aleatorias y física en pasos de 1/120 s. Modifica GRAVITY para la caída, BRAKE para la frenada y Pet.go para las velocidades en píxeles lógicos por segundo.
- **animation.py** selecciona el fotograma según la acción, la distancia o el tiempo. Atlas carga una selección de los PNG originales y guarda en memoria cada escala y orientación según se usa. Para añadir un clip, registra su nombre y número de fotogramas en CLIPS, elige cuándo mostrarlo en pose y activa su estado en motion.py.
- **main.py** gestiona la ventana, el ratón, la bandeja y la geometría del escritorio. Consulta el área útil del monitor principal cada medio segundo. La barra inferior visible marca el suelo. Si se oculta automáticamente, el suelo puede quedar en el borde inferior. Con la barra lateral, Sonic se mueve por la parte inferior del área libre. Un juego a pantalla completa exclusiva puede taparlo.
- **sonic_sprites/** contiene los 162 PNG suministrados sin modificar, incluidos los que quedan disponibles para nuevas acciones. Comprueba los permisos sobre los recursos antes de redistribuirlos.
- **preview.py** es una utilidad opcional que emite vídeo RGB crudo a la salida estándar para FFmpeg (800 × 400 a 30 fps). No la ejecutes directamente en consola. Escenifica una secuencia sobre un fondo de prueba.

## Diagnóstico y pruebas

Para ver errores si no aparece Sonic, abre PowerShell en esta carpeta y ejecuta

```powershell
.\.venv\Scripts\python.exe main.py
```

Para ejecutar las pruebas automáticas sin abrir una ventana visible usa

```powershell
.\.venv\Scripts\python.exe -m unittest -v
```

Las pruebas comprueban límites, animaciones, cambios de tamaño, clic y arrastre con Qt en modo offscreen. Para verificar la integración en Windows, maximiza otra ventana, comprueba los pies sobre la barra, prueba la escala de pantalla habitual y activa y desactiva el paso de clics desde la bandeja.
