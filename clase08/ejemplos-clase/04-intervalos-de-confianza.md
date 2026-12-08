# 4. Intervalos de confianza

Objetivo: leer un intervalo t sin convertirlo en una probabilidad posterior.

Tiempo: 7 minutos. Notebook: `demostrar_cobertura`.

Concepto: para una media, el intervalo es media ± t_{n−1} × s / √n. El nivel 95 % califica al método. En repeticiones y bajo el modelo, el 95 % de esos intervalos cubre el parámetro. Uno ya calculado cubre o no cubre.

Analogía: una red que, fabricada así, atrapa al pez en 95 de cada 100 lanzamientos. Cuando ya la sacaste, el pez está dentro o no. No queda un 95 % de duda sobre ese pez.

Qué decir: «La simulación conoce la media, que es 50. Cuenten cuántos intervalos la cubren. No tiene que salir 95,0 en 200 lanzamientos.»

Pregunta: ¿el parámetro se mueve dentro del intervalo?

Respuesta: no. El parámetro está fijo. Lo que cambia de muestra en muestra es el intervalo.

Error frecuente: decir «hay 95 % de probabilidad de que la media verdadera esté aquí».

Actividad: subir la confianza a 0,99 y notar que el intervalo se ensancha. Más confianza, menos precisión.
