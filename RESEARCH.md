# Cuaderno de investigación del problema 472

23 de diciembre de 2026. Abierto en la [base comunitaria](https://github.com/teorth/erdosproblems/blob/704768c7cd0dac1ad057a8eeb6a6b1bd4b196a0f/data/problems.yaml) y en [Erdős Problem a Day](https://erdosproblemaday.com/problem/472).

## Pregunta y fuentes

Dada una lista finita no vacía de primos estrictamente crecientes q₁,…,qₘ, para cada n ≥ m se elige el menor primo qₙ + qᵢ − 1 con 1 ≤ i < n. Se para si no hay ninguno. ¿Existe una lista inicial cuya prolongación sea infinita? El [texto de Bloom](https://www.erdosproblems.com/472) atribuye la pregunta a Ulam y destaca (3,5). La [formalización](https://github.com/google-deepmind/formal-conjectures/blob/11aee8a777e9185b69223013700ab043598140f5/FormalConjectures/ErdosProblems/472.lean) cita Erdős y Graham (1980), p. 94, para i < n y separa i ≤ n. Con (3,7) la primera convención para y la segunda permite 13.

El [informe de julio](https://erdosproblemaday.com/report/472) calcula diez millones de términos desde (3,5) usando i ≤ n. Da q₁₀₀₀₀₀₀₀ = 437662243, máximo salto 3270 y dos restricciones elementales sobre los índices. También se consultaron [OEIS A389713](https://oeis.org/A389713), el [foro](https://www.erdosproblems.com/forum/thread/472) y búsquedas por número y recurrencia. No se encontró una solución convincente.

## Plan inicial

- Comprobar la regla estricta con criba segmentada. Separar todo cálculo finito de la cuestión de infinitud.
- Probar estimaciones uniformes para la supervivencia de semillas y el crecimiento de órbitas. Contar palabras de índices mediante formas afines en los desplazamientos qᵢ − 1.
- Examinar si las estimaciones para diferencias de primos dan una continuación puntual. Comprobar la dependencia de los cuantificadores antes de inferir infinitud de supervivencias largas.

## Comprobaciones y vías descartadas

El [original, p. 94](https://mathweb.ucsd.edu/~ronspubs/80_11_number_theory.pdf#page=90) imprime i < n y contiene dos desajustes de índices. Se interpreta el paso como q_{n+1} a partir de n = m, de acuerdo con su ejemplo y las versiones actuales. El [informe de Syn](https://maths.syn.gl/research-brief.html) ya describe supervivencias y terminaciones arbitrariamente largas en la variante inclusiva. Realizar una progresión de longitud fija por formas lineales en primos deja que la semilla cambie con la longitud. No da el intercambio de cuantificadores necesario.

Para las diferencias de primos, la condición que haría falta en el paso n es que el número de parejas (qᵢ, qₙ + qᵢ − 1) de primos, con i < n, sea positivo. Ni siquiera una cota excepcional de densidad cero para desplazamientos malos excluiría qₙ − 1. Además se necesita el primer componente en la historia. Los resultados sobre diferencias de primos [de Huang y Wu](https://arxiv.org/abs/1505.00187) no proporcionan esa afirmación. Una reserva fija de desplazamientos tampoco basta, pues acotaría los saltos y daría densidad positiva a los primos.

Para una palabra periódica de instrucciones que solo elija índices fijos o retardos fijos tampoco puede haber infinitud. Una vez que rige el período, la evolución de los últimos valores desplazados q−1 y de las constantes se describe en cada período por una matriz entera M de dimensión d. Para un término primo p que ya lleve d períodos en esa dinámica, la imagen de M^d módulo p es estable y M actúa en ella biyectivamente. Algún período futuro reproduce el estado módulo p, lo que fuerza un múltiplo de p mayor que p.

## Nueva vía

Estudiar la ley de duración de una semilla uniforme de m primos hasta X. Para m comparable a log X, calcular momentos de las alternativas menores que cada ganador, usando [Bienvenu, teorema 1.3](https://arxiv.org/pdf/1607.06625). El filtro módulo 3 permite pasar de una ley de horizontes fijos a una obstrucción permanente si falta el primo 3. En paralelo, una criba uniforme puede acotar todas las órbitas individualmente. Pendientes la redacción y la revisión adversarial.

La primera criba estricta desde (3,5) llega al índice 10^9, con valor 63015107567 y máximo salto 5856. Ver [tabla de control](checkpoints.txt). Se ha pedido una repetición independiente.

## Resultado parcial

La [nota para revisión](output/pdf/ulam.pdf) contiene las demostraciones completas de los resultados parciales. En [el original](ulam.tex), la proposición 3 suma por inclusión y exclusión sobre alternativas más pequeñas que el primo seleccionado. El coste de repetir un candidato es de orden 1/log X para una longitud de prueba fija y m comparable o mayor que log X. Descomponer el producto local da la cadena de residuos del teorema 1. Para m ≤ (log X)^B con B fijo, la proporción de semillas de duración infinita tiende a cero. Si además m/log X tiende a infinito, para cada entero k fijo casi todas hacen al menos k pasos y terminan. El corolario 4 trata el caso inclusivo.

Las [cotas por criba](bounds.tex) permiten fijar todos los primos de la semilla menos el último y acotan el crecimiento de cada órbita. Al agrupar ventanas con r saltos, la contribución de muchos primos que causan colisiones de residuos se controla por un recuento en cajas mediante el teorema chino del resto. Se reaplica la cota a la propia lista de posibles saltos. En particular una órbita infinita tendría densidad relativa cero entre los primos.

## Comprobaciones

- El recorrido de candidatos de [scan.cpp](scan.cpp) y la enumeración inversa de [verify.c](verify.c) reprodujeron por separado las nueve filas de [checkpoints.txt](checkpoints.txt) hasta mil millones de términos. El índice máximo fue 537. El primer salto de 5856 comienza en el término de índice 938160854. Los dos programas se detienen con error si algún límite interno impide certificar el paso. Se ejecutó también `make quick` con un tamaño de segmento diferente.
- [experiment.py](experiment.py) verificó con fracciones 92 identidades locales. Se repitió `make experiment` sin diferencias. Las muestras pseudoaleatorias de la [salida](experiment.txt) y los productos recortados al primo 47 son ilustraciones. Los cálculos de trayectorias finitas y estas muestras quedan fuera de las pruebas asintóticas.

## Obstáculo y próximo paso

La obstrucción módulo 3 no se activa para historias íntegramente congruentes con 1 módulo 3. Tampoco resuelve el caso (3,5), pues el 3 permite salir del residuo 2. La ley límite promedia sobre las semillas y mantiene fijo el número de pasos durante el límite. No permite excluir una semilla excepcional ni garantiza la continuación de una sola. Tampoco se ha probado que todas las semillas paren. Este es el bloqueo para la pregunta completa.

Siguiente paso matemático concreto. Restringir a semillas de primos congruentes con 1 módulo 6. Para una historia inicial fija, el problema es demostrar que la suma de indicadores de primalidad sobre los desplazamientos anteriores no se anula nunca. Como primer objetivo intermedio, estudiar si se puede dar un error uniforme en la aproximación de Bonferroni cuando el horizonte crece con X bajo ese condicionamiento, que elimina la obstrucción absorbente. Esto por sí solo tampoco resolvería la pregunta de existencia.

## Revisión interna

Se encargaron lecturas adversariales independientes sin comunicar una conclusión previa. Se precisó el intervalo de los candidatos, el uso de cajas exteriores, el límite de los ganadores anteriores a la primera reutilización y la aplicación de Bonferroni a cada propuesta con su indicador y con el máximo restringido. Se explicitó que hay que excluir también interferencias de los otros ganadores listados para obtener unicidad. Por ejemplo, con (3,7,11) las propuestas (3,7) y (7,3) dan primos, pero la segunda pierde por el 3 en el primer paso. La estimación separada del error cubre este caso.

La revisión de la criba comprobó los extremos y la uniformidad de las estimaciones. Se añadió la cabecera de cadenas de C++ y se documentó la configuración de macOS. Los revisores son agentes de Codex (GPT-6). La revisión interna no constituye revisión matemática externa. La búsqueda de precedentes incluyó el foro original, el catálogo, GitHub, arXiv y las expresiones sobre la recurrencia, Ulam, terminación, diferencias de primos y congruencias. No se encontró una ley límite previa para este proceso. Esto no establece prioridad.

Una lectura adversarial adicional del corolario inclusivo, de la restricción a módulos libres de cuadrados y de la versión corregida confirmó que no quedaban objeciones matemáticas internas. Se aclaró que los 92 controles locales corresponden a pesos, sin exigir que sumen uno. El manuscrito pasa a difusión como resultado parcial.

## Publicación y envío

El 23 de diciembre de 2026 se publicó la [versión revisada](https://github.com/mocca95/erdos-472-prime-sequences/tree/6f2a8b6e88ffc2406b82e1dba97b8984829d3807). Se verificó la visibilidad pública de GitHub, la coincidencia del identificador de versión y la igualdad byte por byte del PDF descargado sin autenticar y el local.

El mismo día, a las 12:00 UTC, el [formulario](https://erdosproblemaday.com/submit) rechazó por cupo diario agotado el envío del 472 como resultado parcial. Se habían indicado el repositorio, el enlace permanente al PDF, el resumen, el uso de Codex GPT-6, la firma y el permiso para publicar. No se recibió confirmación de admisión ni veredicto. Los campos y la autorización se restauraron para reintentar el envío cuando haya cupo. No se usó correo alternativo.

## Segunda etapa del 472 · criterios de continuación

El objetivo de esta etapa fue encontrar una semilla finita de duración infinita o una obstrucción universal.

Se trabaja en la normalización P = {a>0 tal que 6a+1 es primo}. Si toda la semilla es 1 módulo 6, los términos desplazados y divididos por 6 obedecen a_{n+1}=a_n+a_i, donde i<n es el primer índice con suma en P. Las órbitas desde (7,13), (13,19) y (31,37) alcanzaron 1000 pasos adicionales en una prueba preliminar, mientras que (7,19) se atasca inmediatamente.

- La estrategia de densidad con muchas semillas no controla los términos que reutilizan un ganador. El resultado previo los descarta a horizonte fijo. En una órbita infinita los términos generados se tendrían que usar con índices sin cota.
- Se investiga si un conjunto de desplazamientos obligatorios permite una inducción por escalas para semillas con todos sus primos congruentes con 1 módulo 6.
- En paralelo se buscan restricciones fuertes sobre la dinámica de los índices y una prueba de qué estimaciones de distribución de primos son incapaces, por sí solas, de resolver la pregunta. Se contrastarán estas ideas con una criba y recorridos reproducibles.

### Resultados del segundo estudio

El [segundo manuscrito](output/pdf/continuation.pdf) reúne las pruebas. [Fuente principal](continuation.tex). El segundo estudio amplía la nota anterior. Las pruebas sobre primos verdaderos, los criterios condicionales, los modelos aleatorios y los conjuntos de comparación tienen alcances diferentes.

**Duraciones exactas en primos.** El teorema 1 en [clusters.tex](clusters.tex) fija, para cada L, un conjunto finito D de primos 1 módulo 6. Para cada X suficientemente grande hay al menos una constante por X/(log X)^k bloques de L+1 primos consecutivos entre X y 2X. Con cualquier historia que incluya D y solo contenga primos hasta γ log X, basta elegir el último primo de la semilla dentro de un bloque para realizar cada duración de 0 a L. Todos los bloques funcionan simultáneamente para todas esas historias. D y γ dependen de L. El resultado previo sobre longitudes arbitrarias del [informe de Syn](https://maths.syn.gl/research-brief.html) no da por sí mismo el control simultáneo de la historia. No se afirma prioridad.

Se usó [Bienvenu, teorema 1.3](https://arxiv.org/pdf/1607.06625#page=3) para construir desplazamientos con todas las diferencias positivas más uno primas. La [prueba del teorema 3.1 de Maynard, (6.12) a (6.14)](https://arxiv.org/pdf/1405.2593#page=9) excluye primos ajenos a las formas seleccionadas en todo un intervalo de longitud proporcional a log X. Las formas 30n+13+dᵢ dan además sumas de dos miembros menos uno divisibles por 5. Una primera vía con el teorema 3.4 y congruencias para matar competidores solo daba un hueco final fijo. El argumento con (6.13) permite el hueco creciente. El historial común sigue dependiendo del horizonte, de modo que no se obtiene una sola semilla para todos los horizontes.

**Reducción a conjuntos de desplazamientos.** [certificates.tex](certificates.tex) escribe S = {x ≥ 1 con 6x+1 primo}. Para M fijo en S se definen C ⊆ U ⊆ S, iguales a S hasta M. Cada prueba sobre un posible salto a t solo consulta como desplazamientos valores menores que t/2. En la versión filtrada, U descarta destinos sin posible predecesor y C recoge puntos que un paso estricto no puede saltarse. Una historia acotada inferiormente por C y superiormente por U mantiene las dos inclusiones. Para todo M suficientemente grande, U es incondicionalmente no acotado y contiene infinitos puntos seguidos de huecos de longitud al menos δ log x. El corolario 3 lo prueba con el teorema 1.

Para resolver la existencia por esta vía bastaría hallar un M para el que, en todo x suficientemente grande de U, haya algún c de C estrictamente inferior a x con x+c en S. Esto permite saltos casi tan grandes como x. La condición más sencilla de encontrar un elemento de C en cada intervalo (x,2x) también bastaría, pero puede fallar en conjuntos con una trayectoria infinita. Se incluye un contraejemplo en la sección 3. La recursión no ha demostrado por sí sola el requisito de continuación.

**Restricciones de las trayectorias.** [recurrence.tex](recurrence.tex) prueba que en cualquier órbita infinita la palabra de saltos módulo qₙ, comenzando en n, tiene un prefijo que nunca se repite. Si a partir de algún punto solo se usan índices fijos o retardos de una lista finita, la trayectoria debe crecer exponencialmente. La recurrencia uniforme de esas instrucciones es imposible. La recurrencia simple exigiría caídas de rango módulo los primos visitados, y al cabo de T pasos solo O(√T) de las primeras T podrían haberse producido. Se excluye la recurrencia simple con retardo uno e índices fijos. Una elección no recurrente de índices sin cota sigue sin quedar cubierta.

**Una cota individual y un obstáculo para las estadísticas de parejas.** El teorema 16 en [scarcity.tex](scarcity.tex) vale para toda trayectoria de N términos con longitud de semilla fija, incluso sin exigir el mínimo. Para cada 0 < α < 1 fijo, salvo o(N) índices, el número de compañeros anteriores que dan un primo es a lo sumo

    qₙ / ((log qₙ)² (log log qₙ)^α).

La uniformidad incluye cualquier conjunto finito fijo de excepciones permitidas en los términos. La cota es superior y diverge con qₙ. No implica que quede una pareja. La primera prueba con un solo salto perdió un factor log log X al multiplicar por el número de palabras. La revisión encontró el error. Se corrigió usando cuatro saltos y un segundo momento. La generalización final usa r saltos y un momento de orden k, con α/(1−1/k) < β < r/(r+1). El coste excepcional es O(X^k/(log X)^(5k+2)) tuplas. Con X ≤ 2N(log N)^3 queda absorbido por el término principal. Dos revisores comprobaron estos exponentes.

La [construcción diagonal](comparison.tex) del teorema 15 y las proposiciones siguientes aplica esa cota. Se espera para cada semilla a una fila suficientemente tardía con pocas parejas utilizables, o hasta que se detenga. Se congelan todas las decisiones ya tomadas. Se puede obtener un subconjunto de los primos en el que toda semilla termina, suprimiendo hasta X solo O_ε(X/((log X)² (log log X)^(1−ε))) primos para cada ε positivo. En la otra dirección basta añadir O(log X) enteros para que continúe para siempre una semilla prefijada de al menos dos términos. Otra construcción desplaza grupos de primos y reserva una extensión basada en Fibonacci. Da dos conjuntos anidados que difieren entre sí en O(log X) elementos hasta X y conservan los recuentos reales de cada patrón fijo en cada progresión fija con error O(log² X). Se puede respetar exactamente cualquier prefijo válido completo, incluidos los 10^9 términos de (3,5) ya calculados.

En las cuatro construcciones el recuento de parejas de diferencia h con componente menor hasta X cambia en o(X/(log X)²), **uniformemente para todo 1 ≤ h ≤ X**. No hacen falta diferencias excepcionales para este error. Así, incluso una hipotética cota inferior uniforme de orden X/(log X)² para todas las diferencias pares se transferiría a un subconjunto de primos donde todas las semillas terminan. Esta vía no puede cerrar la pregunta usando solo esos recuentos. Los conjuntos modificados no son el conjunto de todos los primos. No se ha demostrado una independencia lógica ni la imposibilidad de otros métodos.

**Modelos y criterio local.** [anchors.tex](anchors.tex) da dos hipótesis suficientes sobre ventanas y parejas sin usar el recorrido. Se restringió la elegibilidad de las tablas desde ⌊log Y⌋ para evitar exigir huecos artificiales de tamaño (log Y)^(3/2) a causa de tablas que no contienen desplazamientos pequeños. La hipótesis B para la tabla entera ya implicaría una pareja en la progresión con diferencia 6x y componente menor O((log x)^4) para cada 6x+1 primo grande. No se demostró para los primos. El teorema 11 prueba el criterio para C sin filtro bajo A y B. La proposición 12 las verifica casi seguramente en un modelo de inclusiones independientes con filtro de divisibilidad creciente. [wheel.tex](wheel.tex) estudia otro modelo de criba creciente en el que la semilla prefijada (7,13) sobrevive con probabilidad positiva. La independencia de los nuevos ensayos se usa en los dos modelos. La primalidad real no ofrece esa hipótesis.

### Experimentos locales reproducibles

Ejecutar `make check-local` y `make continuation` dentro de erdos-472. El primer objetivo compila C++17 y C11, ejecuta Python y coteja cada salida con su archivo de control. El segundo recompila el manuscrito de esta etapa. Los datos finitos no fundamentan las cotas asintóticas.

- [certificates.cpp](certificates.cpp) y [covercheck.c](covercheck.c) usaron cribas y algoritmos independientes. Para cada uno de los 3.420.451 valores de S entre 2 y 20.000.000 hay un salto permitido entre los 75 elementos de C hasta 173. El máximo mínimo 173 aparece por primera vez en 9.269.593. Al retirar ese último desplazamiento, la semilla formada por el prefijo restante y 9.269.593 se detiene inmediatamente. Esto comprueba el corte óptimo entre prefijos de C, sin afirmar minimalidad para otros conjuntos.
- Los mismos programas comprobaron los extremos exactos de la proposición 4. Hay 1.780.875 primos normalizados hasta 9.999.997. Se fijan 75 y el último. De los 1.780.799 opcionales solo nueve pueden ganar antes de cruzar 20.000.000. Los 512 casos dan mínimo 1.178.912 y máximo 1.180.421 pasos para el primer cruce. Uno de los programas enumera máscaras y el otro bifurca al primer candidato cuyo estado aún no está decidido. Véanse [salida completa](certificates.txt) y [control independiente](covercheck.txt).
- En [measure.cpp](measure.cpp) y [su salida](measure.txt), desde (7,13) hay 2.482.563 términos hasta el límite normalizado. El último primo es 119.999.899. El siguiente es 120.000.007. El máximo salto normalizado es 156. A escala 20.000.000, 1.114.275 anclas de la tabla del prefijo fueron visitadas, con 58.640 parejas antes de restricciones de residuos. Entre los 1.639.577 valores de S en la mitad superior hubo un mínimo de 740 testigos de la prueba de salida con esa tabla. Estas escalas son demasiado pequeñas para la elegibilidad asintótica. En la última fila hay 479.961 parejas de la progresión y 353.770 con primer miembro en la historia. Un barrido adicional con criba impar y selección por diferencias confirmó los dos recuentos.
- [smallcheck.py](smallcheck.py) comprueba por fuerza bruta 38.557 casos de la recursión, con y sin filtro, sobre subconjuntos de los primeros diez enteros. También verifica cuatro prefijos y 231 términos artificiales adicionales en cada uno para la construcción de comparación. [Salida](smallcheck.txt).

### Revisión, bloqueo y siguiente paso

Se encargaron revisiones adversariales sin comunicar el veredicto. Además del error de la primera cota de huecos, se precisaron la recurrencia uniforme, los índices nuevos de los bloques aleatorios, los bordes de los grupos borrados, el prefijo arbitrario, las formas no constantes y el último cruce necesario para aplicar el lema de anclas. La última revisión incluyó la versión con el intervalo completo de Maynard, las tablas filtradas, los dos programas y los momentos generales. No quedan objeciones internas conocidas a estos resultados parciales. Los revisores son agentes de Codex, no árbitros externos.

El 472 sigue abierto. El bloqueo positivo concreto es pasar de controlar parejas para cada diferencia a tener al menos una cuyo primer miembro esté certificado como parte de la historia. La construcción del corolario 18 prueba la insuficiencia de la información agregada incluso con uniformidad en todas las diferencias. El bloqueo negativo es que ninguna cota superior obtenida llega a cero y el argumento modular de recurrencia deja fuera instrucciones generales.

El siguiente paso que podría distinguir a los primos de las construcciones es acotar, en el conjunto filtrado U, el número de x para los que **todos** los 6(x+c)+1 con c en C y c < x tienen un divisor primo hasta su raíz cuadrada. Para el teorema 2 bastaría demostrar que este número queda acotado al crecer el corte, para algún M fijo grande. Una estimación de densidad cero no bastaría. Se necesitaría información de divisibilidad vinculada a C, más allá de los pares del corolario 18. No se ha encontrado esa estimación ni una prueba de terminación universal. El segundo manuscrito se presenta para revisión como resultado parcial.
