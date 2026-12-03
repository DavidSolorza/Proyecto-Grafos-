# Propuesta Técnica: Grabación Automatizada de Videotutorial con Movimiento Humano

## 1. Qué se va a construir
Un módulo modular de automatización y grabación de video (en `scripts/tutorial_recorder/` o equivalente aprobado) que ejecute de forma autónoma las **9 escenas** descritas en `docs/guion_videotutorial_espanol.md`, simulando movimiento de cursor humano (curvas suaves con aceleración/desaceleración, pausas explicativas moderadas y efecto visual de clic) y generando los archivos de video listos para editar o entregar.

## 2. Por qué y análisis de entorno
- **Estado actual del entorno:** Ya están instalados en Python `playwright`, `opencv-python` (`cv2`), `imageio`, `Pillow` y `pygame`. No es necesario compilar `ffmpeg` desde el código fuente ni instalar software externo adicional.
- **Ambigüedad detectada:** El proyecto cuenta con dos interfaces:
  1. **Frontend Web (`frontend/`)**: Se ejecuta en navegador (Vite) y puede automatizarse y grabarse directamente con **Playwright** (`record_video_dir`) + cursor visual inyectado en el DOM.
  2. **Cliente Desktop Pygame (`desktop/main.py`)**: Es la interfaz indicada explícitamente en `docs/guion_videotutorial_espanol.md` (línea 7) para el videotutorial. Puede automatizarse con eventos de ratón suaves + cursor dibujado y grabarse directamente frame a frame con `pygame` + `cv2`/`imageio` en `.mp4`.

## 3. Arquitectura propuesta (Archivos < 150 líneas)
Siguiendo el contrato de gobernanza (máximo 150 líneas por archivo, responsabilidad única):

1. `human_cursor.py`:
   - Generación de trayectorias suaves (interpolación cúbica / easing) entre coordenadas.
   - Pausas configurables entre acciones (ritmo explicativo moderado: ~0.6 s–1.2 s en desplazamientos, ~1.5 s–2.5 s de lectura tras cada acción).
2. `video_writer.py`:
   - Conversión/exportación a `.mp4` (H.264/mp4v) mediante `cv2` / `imageio` (para Pygame o post-procesado de `.webm` de Playwright).
3. `scenes_part1.py` y `scenes_part2.py`:
   - Definición declarativa de las escenas 1–5 (Juan Sebastián) y escenas 6–9 (David Josué) alineadas con `docs/guion_videotutorial_espanol.md`.
4. `run_tutorial_recording.py`:
   - Orquestador CLI para grabar todas las escenas o una escena específica (ej. `--scene 5` o `--all`), levantando el servidor/cliente limpio automáticamente.

## 4. Beneficios e impacto
- **Cero errores manuales:** Los tiempos, clics y escenarios (`general_p_tardo`, `puentes`, `gran_ciudadela`) se ejecutan exactamente como en el guion.
- **Cursor visible y ritmo natural:** Movimiento fluido sin saltos bruscos, fácil de seguir mientras se narra encima.
- **Modular y reutilizable:** Si cambia una escena, se regraba solo ese bloque en segundos.

## 5. Puntos a confirmar antes de ejecutar
1. **Interfaz objetivo:** ¿Grabamos el **navegador (`frontend/`)** con Playwright, la **ventana Pygame (`desktop/main.py`)** como indica el guion, o prefieres empezar por una de ellas?
2. **Formato de salida:** ¿Un video por escena (ideal para que cada integrante narre su parte) o un video continuo completo?
