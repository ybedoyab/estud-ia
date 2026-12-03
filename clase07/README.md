# Clase 07. Data Warehouse, modelado dimensional y SQL avanzado

Jueves 3 de diciembre de 2026, 18:00 a 21:00. La herramienta de la sesión es DBeaver. El notebook de Colab repite las mismas consultas.

No se crea infraestructura. Se lee el esquema `curso` del almacén de la clase 02.

## Orden para dar la clase

Abre `ejemplos-clase/00-como-dar-la-clase.md` y sigue la numeración. Cada archivo trae la frase, la consulta y el resultado medido.

Los SQL están en `sql/`. `sql/CONSULTAS_CLASE07.sql` los junta en el mismo orden. Ejecuta bloque a bloque.

`sql/EJERCICIOS_ESTUDIANTES.sql` está comentado. Copiar un ejercicio no debe lanzar el archivo entero. Las soluciones están en `sql/SOLUCIONARIO_DOCENTE.sql`.

## Notebook

- `notebooks/EstudIA_Clase07_PRACTICA.ipynb`
- `notebooks/EstudIA_Clase07_PROFESOR.ipynb`

La conexión del notebook usa TLS `verify-full` y el certificado del laboratorio. DBeaver sigue en SSL `require`, como en la clase 02. La contraseña se pide con `getpass` y no se imprime.

Si no hay red, `ESTUDIA_MODO=respaldo` abre un DuckDB de cuatro ventas. Ese modo no es PostgreSQL y no reproduce los 50 000 registros.

## Para las diapositivas

Pasa a ChatGPT, en este orden:

1. `RESUMEN_PARA_CHATGPT.md`
2. `PLAN_DIAPOSITIVAS.md`
3. `docs/RESULTADOS_ESPERADOS.md`
4. `assets/`
5. `ejemplos-clase/00-como-dar-la-clase.md`

## Qué no hacer

No hagas `INSERT`, no crees vistas y no ejecutes `EXPLAIN ANALYZE` en el servidor compartido. No muestres correos de clientes. No subas contraseñas.
