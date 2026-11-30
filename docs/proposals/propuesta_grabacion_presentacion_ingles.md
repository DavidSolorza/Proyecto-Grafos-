# Propuesta Técnica: Grabación Automatizada de la Presentación en Inglés (5 Partes / Speakers)

## 1. Qué se va a construir
Un generador automatizado de video para la presentación técnica en inglés (`docs/guion_presentacion_ingles.md`), produciendo **5 archivos de video MP4 independientes** grabados frame a frame desde el cliente de escritorio Pygame (`desktop/tardo_ui`) con cursor humano procedural, clics animados y pausas sincronizadas exactamente con la duración de los videos de los integrantes del pantallazo adjunto:

| Parte / Archivo | Speaker y Tema | Duración Pantallazo | Frames (30 fps) | Escenario(s) Utilizado(s) |
| :--- | :--- | :--- | :--- | :--- |
| **Video 1**: `english_part_01_intro_graphs.mp4` | **Speaker 1:** Introduction & Dual Graph Representation | **2:30** (150 s) | 4,500 | `escenario_general_p_tardo.json` |
| **Video 2**: `english_part_02_mst_greedy.mp4` | **Speaker 2:** MST (Kruskal) & Greedy Tower Allocation | **1:18** (78 s) | 2,340 | `escenario_general_p_tardo.json` |
| **Video 3**: `english_part_03_combat_convoy.mp4` | **Speaker 3:** Ballistic Combat & Reactive Convoy Rerouting | **1:25** (85 s) | 2,550 | `escenario_gran_ciudadela.json` |
| **Video 4**: `english_part_04_bridges_helicopter.mp4` | **Speaker 4:** Dynamic Bridges, Logistics & Helicopters | **0:22** (22 s) | 660 | `escenario_puentes.json` |
| **Video 5**: `english_part_05_complexity_endgame.mp4` | **Speaker 5 / All:** Complexity, Full Match & Conclusions | **2:18** (138 s) | 4,140 | `escenario_asedio_final.json` |

**Duración Total:** **7 minutos 53 segundos (473 segundos / 14,190 frames)**, coincidiendo segundo a segundo con el material grabado por el equipo.

---

## 2. Acciones y Coreografía de Cada Video

### Video 1: Speaker 1 – Dual Graphs & Architecture (150 s)
- **00:00 - 00:25:** Arranque en limpio, verificación de estado del backend local, carga interactiva de `escenario_general_p_tardo.json` mediante el selector nativo.
- **00:25 - 00:55:** Exploración de $G_E$ (Grafo Elevado): Base con rombo blanco, waypoints $V_T$, helipuerto $V_H$, candidatos a torre $V_C$ con elevación $z$.
- **00:55 - 01:25:** Exploración de $G_M$ (Grafo Laberinto): Entrada verde, intersecciones naranja, corredores con línea punteada, salida roja. Inspección de tooltips con costos $w(e)$ y tiempos.
- **01:25 - 02:00:** Demostración de independencia de ambos grafos: capas toggles ($G_E$ solo, $G_M$ solo, ambas capas simultáneas).
- **02:00 - 02:30:** Inspección de métricas de escenario y validaciones en verde sin librerías externas de grafos.

### Video 2: Speaker 2 – Kruskal MST & Greedy Tower Formula (78 s)
- **00:00 - 00:20:** Transición a la pestaña `Planificación`. Clic en `Calcular plan`.
- **00:20 - 00:45:** Visualización del Árbol de Expansión Mínima $T_E$ en cian (`#06B6D4`) y explicación de la estructura Union-Find propia con compresión de caminos.
- **00:45 - 01:05:** Activación del radio de vigilancia $R_v$, mostrando círculos dorados translúcidos y corredores cubiertos $C(p)$.
- **01:05 - 01:18:** Inspección de la fórmula voraz $S(p) = \frac{C(p)}{1 + D_T(B,p)/D_0}$ y desglose paso a paso de candidatos en el panel derecho.

### Video 3: Speaker 3 – Ballistic Combat & Convoy Rerouting (85 s)
- **00:00 - 00:25:** Carga de `escenario_gran_ciudadela.json`. Transición a `Simulación`. Contratación de soldados (Infantería, Francotiradores, Artilleros).
- **00:25 - 00:50:** Despacho de tropas a torres y visualización de los 3 slots circulares de capacidad por torre.
- **00:50 - 01:10:** Avance del reloj lógico ($\Delta t = 0.25$ s). Demostración del alcance balístico $R_{\text{eff}} = R_{\text{base}}(1+\beta z)$ y daño concentrado / AOE.
- **01:10 - 01:25:** Movimiento del convoy enemigo y recálculo reactivo en intersecciones basado en peligro $w(e) = t(e) + \alpha P(e)$ reflejado en el log explicativo.

### Video 4: Speaker 4 – Bridges, Helicopters & Repair (22 s)
- **00:00 - 00:10:** Carga de `escenario_puentes.json`. Despacho de motos sobre puente $V_{\text{BASE}}-V_{T1}$, reduciendo su resistencia $\text{HP} \leftarrow \text{HP}-1$.
- **00:10 - 00:18:** Colapso a rojo punteado y activación de la cuadrilla de reparación con contador regresivo.
- **00:18 - 00:22:** Despacho en helicóptero (capacidad 4) y demostración de redirección de excedentes a torre cercana.

### Video 5: Speaker 5 – Complexity, Full Match & Victory (138 s)
- **00:00 - 00:30:** Carga de `escenario_asedio_final.json`, cálculo de plan defensivo robusto y despliegue estratégico combinado (motos y helicópteros).
- **00:30 - 01:15:** Simulación en velocidad dinámica (1x, 2x, 5x) mostrando combate sostenido, preservación de invariantes de presupuesto y no saturación.
- **01:15 - 01:38:** Destrucción completa del convoy enemigo, despliegue del banner de Victoria (`VICTORIA`), revisión final de la bitácora y cierre técnico.

---

## 3. Arquitectura de Implementación (< 150 Líneas por Archivo)
Para cumplir con la gobernanza de Antigravity:
1. `scripts/tutorial_recorder/scenes_english.py` (dividido en 2 submódulos si excede 150 líneas: `scenes_english_p1_p2.py` y `scenes_english_p3_p5.py`):
   - Definición de las 5 escenas sincronizadas en tiempo real con padding exacto de frames para garantizar la duración requerida.
2. `scripts/tutorial_recorder/run_recording_english.py`:
   - Orquestador de línea de comandos para grabar `--part 1`, `--part 2`, `--part 3`, `--part 4`, `--part 5` o `--all`.
3. Reutilización completa del motor gráfico nativo: `TutorialDriver`, `HumanCursor`, `Mp4Recorder` existentes sin dependencias adicionales.

---

## 4. Próximo Paso
¿Estás de acuerdo con este plan de escenas y duraciones exactas para proceder con la generación de los 5 videos en `videos/`?
