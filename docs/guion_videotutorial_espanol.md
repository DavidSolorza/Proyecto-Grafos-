# Guion del videotutorial — General P. Tardo

Actualizado el 29/11/2026.

## Antes de grabar

Se graba la ventana **Pygame**, que es la interfaz que pide el enunciado. El PDF (§14) pide un "videotutorial del sistema funcionando" y no fija duración ni formato.

- [ ] Actualizar la rama `main` y ejecutar desde la raíz del proyecto: `python desktop/main.py` (inicia también el servidor).
- [ ] Cerrar antes cualquier otro `run.py`, para que la partida empiece vacía.
- [ ] Crear en el Escritorio un archivo `malo.json` con el texto `esto no es json`.
- [ ] Tener a mano la carpeta `docs/`, donde están los escenarios.
- [ ] Maximizar la ventana, grabar a 1080p y silenciar las notificaciones.
- [ ] Ensayar una vez completo con cronómetro.

## Reparto y tiempos

Cada integrante graba un bloque seguido, así que hay un solo relevo. Cada uno muestra lo que le corresponde según `distribucion_tareas.md`. El video dura unos 10 minutos.

| Escena | Quién | Tema | Escenario | Duración |
| --- | --- | --- | --- | --- |
| 1 | Juan Sebastián | Presentación y arranque | ninguno | 0:30 |
| 2 | Juan Sebastián | Carga del JSON y rechazo de archivos inválidos | general_p_tardo | 1:15 |
| 3 | Juan Sebastián | Los dos grafos | general_p_tardo | 0:45 |
| 4 | Juan Sebastián | Árbol mínimo y torres | general_p_tardo | 1:15 |
| 5 | Juan Sebastián | Transporte terrestre y puentes | puentes | 1:30 |
| 6 | David Josué | Controles y derrota sin defensa | general_p_tardo | 0:50 |
| 7 | David Josué | Helicóptero, presupuesto y rechazos | general_p_tardo | 1:15 |
| 8 | David Josué | El convoy decide su ruta | gran_ciudadela | 1:30 |
| 9 | David Josué | Victoria y cierre | general_p_tardo | 1:15 |

Juan Sebastián habla unos 5:15 y David Josué unos 4:50. Los archivos se llaman `escenario_<nombre>.json`.

## Guion de Juan Sebastián (escenas 1 a 5)

Este bloque muestra desde el arranque hasta la reconstrucción de un puente. En cada escena, **Hacer** son los clics, **Se ve** es lo que debe aparecer y **Decir** es el texto sugerido.

### Escena 1. Presentación y arranque

**Hacer:** ejecutar `python desktop/main.py` y dejar abierta la pestaña **Inicio**.

**Se ve:** "Backend conectado" y "Sin escenario cargado".

**Decir:**

> Hola, somos Juan Sebastián Naranjo y David Josué Solorza. Este es nuestro proyecto de Estructuras de Datos, "La derrota del dictador General P. Tardo". Un convoy de máquinas cruza un laberinto y la resistencia humana lo ataca desde una red elevada. Los algoritmos están en un servidor Flask y los hicimos nosotros, sin librerías de grafos. Lo que ven es el cliente Pygame. La aplicación empieza vacía.

### Escena 2. Carga del JSON y rechazo de archivos inválidos

**Hacer:**

1. **Seleccionar archivo...** y elegir `docs/escenario_general_p_tardo.json`.
2. Señalar el resumen y las tres validaciones en verde.
3. Cargar `malo.json`.
4. Cargar `dos_bases.json`: es una copia del escenario anterior donde se cambió `"TRANSIT"` por `"BASE"` (línea 46). Prepararla antes de grabar.

**Se ve:** presupuesto $2000, K = 3, convoy de 1 tanque, 1 camión y 2 robots. Luego los mensajes "El archivo no es un JSON válido" y "Escenario inválido: GE: debe haber exactamente una BASE". El escenario activo no cambia.

**Decir:**

> Todo el escenario llega en un archivo JSON: los dos grafos, el convoy, el presupuesto y los parámetros. Antes de construir los grafos, el servidor valida que haya una sola base, que la base tenga componente conexa y que exista camino de la entrada a la salida. Si el archivo no es JSON, o tiene dos bases, se rechaza con el motivo y se conserva el escenario anterior.

### Escena 3. Los dos grafos

**Hacer:** abrir **Los grafos**; pulsar **Red elevada GE**, **Laberinto GM** y **Ambas capas**; hacer clic en un vértice.

**Se ve:** los datos del vértice y el camino `M_ENTRADA > M_N1 > M_N2 > M_SALIDA (t = 23s)`.

**Decir:**

> Hay dos grafos guardados como listas de adyacencia. GE es la red elevada de los humanos, con la base, las torres candidatas y el helipuerto. GM es el laberinto del convoy, con una entrada y una salida. Cada vértice tiene coordenadas y altura. Este es el camino inicial de menor costo, calculado con Dijkstra: 23 segundos.

### Escena 4. Árbol mínimo y torres

**Hacer:**

1. Abrir **Plan de defensa** y pulsar **Calcular plan**.
2. Mostrar los botones **Árbol** y **Radios**.
3. Señalar la tabla de torres y el paso a paso.

**Se ve:** 2 torres (`V_C1`, `V_C2`), cobertura 100 %, árbol de 4 aristas y 45 s, 3 de 3 corredores vigilados.

**Decir:**

> Primero Kruskal, con Union-Find, arma el árbol de expansión mínima de la red: une los vértices alcanzables con el menor tiempo total, 45 segundos. Después un algoritmo voraz elige las torres con la puntuación S(p) = C(p) / (1 + D_T / D0). C(p) es la longitud de corredor nueva que vigila la candidata y D_T es su tiempo desde la base por el árbol. V_C1 obtiene 75 / (1 + 20/50) = 53.57 y gana. En la segunda vuelta, V_C2 aporta los 40 que faltaban, con 23.53. Con dos torres cubrimos todo, aunque podíamos usar tres.

### Escena 5. Transporte terrestre y puentes

**Hacer:**

1. En **Inicio**, cargar `docs/escenario_puentes.json`; en **Plan de defensa**, **Calcular plan**; abrir **Simulación**.
2. Pulsar **Infantería $100** cuatro veces.
3. Elegir `S1`, destino `V_C1`, **A pie (1)**, **Enviar**.
4. Elegir `S2` y `S3`, destino `V_C1`, **Moto (1-2)**, **Enviar**.
5. Pulsar **2x** e **Iniciar**; pausar poco después de que el reloj pase de 38 s.

**Se ve:**

| Reloj | Qué ocurre |
| --- | --- |
| 5 s | el puente `E_E1` baja de 3/3 a 2/3 |
| 8 s | `E_E2` colapsa y empieza una cuenta de 30 s; `S2` y `S3` llegan |
| 8.25 s | `S4` empieza a reconstruir |
| 12.25 s | `S1` queda detenido en `V_T1` |
| 38 s | el puente vuelve y `S1` reanuda solo |

**Decir:**

> Los soldados se compran en la base y viajan por la ruta más rápida con Dijkstra, usando un montículo binario propio. Uno va a pie y tarda 20 segundos; dos van en una moto y tardan 8. Cada cruce desgasta el puente, y la moto cuenta una sola vez aunque lleve dos personas. El segundo puente tenía una sola vida y colapsa. El soldado que sigue en la base lo reconstruye durante 30 segundos. El que venía a pie no encuentra ruta, espera, y continúa cuando el puente vuelve. Ahora David muestra el combate.

## Guion de David Josué (escenas 6 a 9)

Este bloque muestra el reloj, el helicóptero, las decisiones del convoy y el final de la partida. Empieza cargando otra vez el escenario simple.

### Escena 6. Controles y derrota sin defensa

**Hacer:**

1. En **Inicio**, cargar `docs/escenario_general_p_tardo.json`; en **Plan de defensa**, **Calcular plan**; abrir **Simulación**.
2. Señalar el mapa, el presupuesto, los botones de compra, el panel del convoy y la bitácora.
3. Sin comprar nada, pulsar **5x** e **Iniciar**.

**Se ve:** a los 23 s, **Derrota** porque una máquina viva llegó a la salida.

**Decir:**

> Gracias, Juan. La simulación usa un reloj lógico que avanza en pasos de un cuarto de segundo, así que las mismas órdenes dan siempre el mismo resultado. Se puede pausar, avanzar de a un segundo o acelerar. Primero, sin defensa: el convoy, con un tanque, un camión y dos soldados robot, toma su camino más corto y llega a la salida a los 23 segundos. Perdemos.

### Escena 7. Helicóptero, presupuesto y rechazos

**Hacer:**

1. Pulsar **Jugar de nuevo**.
2. Comprar cuatro veces **Infantería $100** y elegir `S1` a `S4`.
3. Destino `V_C1`, **Helicóptero (hasta 4)**, **Enviar**. Señalar el presupuesto.
4. Pulsar **+1 s** tres veces.
5. Comprar una quinta infantería y enviar `S5` a pie a `V_C1`.
6. En **Plan de defensa**, pulsar **Recalcular plan**.

**Se ve:**

| Momento | Resultado |
| --- | --- |
| Al enviar | $1400 disponibles, $200 reservados, quedan 2 vuelos |
| Segundo `+1 s` | aterriza en `V_C1`, bajan 3 (torre 3/3) y 1 sigue hacia `V_C2` |
| Tercer `+1 s` | el cuarto baja en `V_C2`; reservado $0 |
| Enviar `S5` | "La torre V_C1 no tiene capacidad libre (ocupantes + reservas)" |
| Recalcular | "El enfrentamiento ya inició: las torres no se pueden reubicar" |

**Decir:**

> El helicóptero lleva hasta cuatro soldados. Al despegar, los $200 quedan reservados y se reserva cupo en la torre. Cada torre admite tres, así que bajan tres en V_C1 y el excedente vuela a la siguiente torre. El vuelo se cobra y se cuenta una sola vez. El sistema también rechaza lo que rompe las reglas: un cuarto soldado en una torre llena, o mover las torres cuando el combate ya empezó. En los dos casos no cambia nada.

### Escena 8. El convoy decide su ruta

**Hacer:**

1. En **Inicio**, cargar `docs/escenario_gran_ciudadela.json`; **Calcular plan**; abrir **Simulación**.
2. Comprar tres veces **Francotirador $300** y elegir `S1`, `S2` y `S3`.
3. Destino `V_C1`, **Helicóptero (hasta 4)**, **Enviar**.
4. Pulsar **+1 s** cuatro veces y leer **¿Por qué ese camino?**
5. Pulsar **+1 s** tres veces más y leerlo de nuevo.
6. Abrir la pestaña **Corredores** y volver a **Bitácora**.

**Se ve:** el plan tiene 4 torres y 77.1 % de cobertura. En `M_N1` aparece "Evita retroceder" y toma `M_C03`. En `M_N3` toma `M_C05` hacia `M_N4` (costo 289.5) en vez de `M_C06` (339.5).

**Decir:**

> En este escenario grande se ve que el convoy reacciona. Para cada corredor estima el peligro P(e) según el daño por segundo de los soldados que lo alcanzan, y le asigna el peso w(e) = t(e) + alfa por P(e). En cada intersección vuelve a calcular con Dijkstra la mejor ruta a la salida. En M_N1, regresar parecía más barato, pero evita retroceder porque hay otra salida. En M_N3, sin defensa habría ido hacia M_N5; con nuestros francotiradores prefiere M_N4. La interfaz muestra cada opción con su costo.

### Escena 9. Victoria y cierre

**Hacer:**

1. En **Inicio**, cargar `docs/escenario_general_p_tardo.json`; **Calcular plan**; abrir **Simulación**.
2. Comprar dos veces **Francotirador $300**.
3. Elegir `S1` y `S2`, destino `V_C1`, **Moto (1-2)**, **Enviar**.
4. Pulsar **5x** e **Iniciar**. Al terminar, recorrer la **Bitácora**.

**Se ve:** llegan a los 8 s, disparan desde los 8.25 s y a los 14.25 s hay **Victoria por eliminación**, con $1750 disponibles y $350 ganados.

**Decir:**

> Ahora sí defendemos, con dos francotiradores en V_C1. La altura de la torre amplía su alcance. No disparan en el instante en que llegan, sino en el siguiente, y atacan primero a la máquina con menos vida. El artillero, en cambio, hace daño de área. Cada máquina destruida paga su recompensa una sola vez. A los 14.25 segundos no queda ninguna: ganamos. También se gana si se resiste hasta el límite de tiempo. Así funciona nuestro sistema, con grafos y algoritmos hechos desde cero. Gracias por vernos.

## Revisión final y problemas frecuentes

Antes de entregar, comprueben que el video cumple lo siguiente.

- [ ] Aparecen y hablan los dos integrantes.
- [ ] Se ven la carga del JSON, los dos grafos, el plan, los tres medios de transporte, un puente reconstruido, una victoria y una derrota.
- [ ] Los textos y números de la pantalla se leen.
- [ ] Cada uno puede explicar sin leer lo que dijo, porque la sustentación lo pregunta.
- [ ] El video de explicación en segunda lengua se entrega aparte (§14).

Si algo falla durante la grabación:

| Problema | Solución |
| --- | --- |
| No aparece "Backend conectado" | cerrar todo, liberar el puerto 5000 y volver a ejecutar `python desktop/main.py` |
| Falta un módulo al arrancar | `python -m pip install -r requirements-dev.txt` dentro de `backend` |
| Se equivocan en una orden | **Reiniciar** (conserva el plan) y repetir la escena |
| Las cifras no coinciden | reiniciar la escena y dar todas las órdenes antes de **Iniciar** o **+1 s** |
| No abre el selector de archivos de Windows | usar el selector de la ventana y **Ejemplos del proyecto** |

Las secuencias y cifras de las escenas se ensayaron el 29/11/2026 con el código de `main`, accionando el cliente Pygame sin pantalla. Falta un ensayo en su equipo con Windows, para ajustar el ritmo y los tiempos, que son estimados.
