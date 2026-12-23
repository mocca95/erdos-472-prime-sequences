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
