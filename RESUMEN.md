# Qué hemos demostrado para el problema 25 de Erdős

Imagina una lista infinita de reglas. Una regla dice «tacha los números que dejan resto 2 al dividir por 5» y empieza a aplicarse a partir del 5. Otra podría tachar los que dejan resto 8 al dividir por 11 y empezaría en el 11. Cada divisor de la lista se usa una sola vez. Cuando llegas al número 100, ninguna regla con divisor mayor que 100 puede tacharlo.

Erdős pregunta si la proporción de números que sobreviven se estabiliza cuando cada entero $n$ cuenta con peso $1/n$. Ese promedio se llama densidad logarítmica.

## El resultado

Para una familia amplia de listas hemos demostrado que la proporción se estabiliza incluso contando todos los enteros con el mismo peso. Es la densidad natural. Además, su valor se obtiene estudiando listas finitas, donde el patrón se repite, y pasando al límite.

Por ejemplo, se puede escoger cualquier primo suficientemente grande $p$ y multiplicarlo por **cualquier** entero positivo $d$ hasta $\exp((\log p)^{0.49})$. Se permite usar todos esos productos, o solo algunos, y escoger el resto de cada uno con total libertad. Los factores de $d$ pueden ser cada vez más numerosos.

La regla general es más amplia. Fijamos un exponente positivo menor que $1/2$. En cada divisor $q$ de la lista contamos los primos que aparecen una sola vez en su factorización y superan $\exp((\log q)^\theta)$, donde $\theta$ es ese exponente. Pedimos que ese recuento tenga una cota fija para toda la lista. Los primos menores pueden aparecer sin límite y también se admiten potencias repetidas.

## Por qué supone un avance

Un resultado anterior de Plasma AI ponía un límite al número de **todos** los primos que aparecen una sola vez. Hemos conseguido que solo cuenten los que superan el umbral. El [ejemplo](EXAMPLE.md) muestra una lista donde el recuento anterior crece indefinidamente y el nuevo vale dos. En ella los restos también incumplen varias hipótesis de otros trabajos.

La dificultad es que una lista infinita puede acumular muchas reglas nuevas justo cuando se intenta medir la proporción. Separamos los factores grandes de los pequeños y medimos el error de aproximación en los lugares donde una regla concreta puede tachar un número. Eso evita sumar una copia del error por cada combinación de primos.

## Qué queda pendiente

El problema general permite que también crezca el número de primos grandes. El argumento pierde un factor exponencial en ese número y deja de controlar el resultado. La [demostración](density.pdf) es analítica. Los programas revisan identidades finitas con aritmética exacta. La revisión interna se hizo con agentes de IA y aún falta una revisión externa.
