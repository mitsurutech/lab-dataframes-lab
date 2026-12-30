# Laboratorio de pandas, Polars y DuckDB con Docker Compose: una pregunta sobre datos hecha de tres maneras

[English](README.md) | [Français](README.fr.md) | [Español](README.es.md) | [日本語](README.ja.md) | [Deutsch](README.de.md)

[![check](https://github.com/mitsurutech/lab-dataframes-lab/actions/workflows/check.yml/badge.svg)](https://github.com/mitsurutech/lab-dataframes-lab/actions/workflows/check.yml)

Un **laboratorio de análisis de datos** listo para el aula, de la [plataforma de aprendizaje MitsuruTech](https://mitsurutech.co.uk/es/learning), donde colegios, institutos y universidades dan a cada estudiante sus propias bases de datos, contenedores y terminal en el navegador. Cada estudiante recibe un Python con tres herramientas de datos juntas, **pandas**, **Polars** y **DuckDB**, un fichero de datos, un trimestre de ventas inventadas en los tres mostradores de la cafetería de un centro, y scripts cortos que le hacen la misma pregunta con cada herramienta: ¿cuánto ingresó cada mostrador? Un último script pregunta a las tres y comprueba que sus respuestas coinciden.

Es un único archivo `docker-compose`, `compose.yaml`, y funciona igual en tu propio equipo que en la plataforma, donde cada estudiante recibe una copia privada sin salida a internet. No se descarga nada aparte de la única imagen fijada.

## Qué contiene

Un solo servicio, `data`, sobre [`ghcr.io/mitsurutech/dataframes-python`](https://github.com/mitsurutech/dataframes-python-image), una imagen nuestra construida en abierto a partir de la imagen oficial de Python 3.12 con pandas, Polars, DuckDB y PyArrow instalados desde PyPI con hashes comprobados. Se ejecuta con una cuenta sin privilegios y 512 MB de memoria. El punto de entrada escribe cada fichero en su carpeta de trabajo a partir de texto fijo; `src/` tiene los mismos ficheros para leerlos, y `test/check.sh` comprueba que coinciden.

- `sales.csv`, creado al arrancar el laboratorio por `make_data.py` a partir de una semilla fija, así que cada copia tiene las mismas 6.000 filas (day, counter, item, qty y pence). El dinero va en peniques enteros, así que un total es exacto en cada herramienta.
- `look.py`, un primer vistazo al fichero con pandas.
- `ask_pandas.py`, `ask_polars.py` y `ask_duckdb.py`, la misma pregunta con cada herramienta: los peniques que ingresó cada mostrador.
- `compare.py`, que pregunta a las tres, ordena las respuestas y comprueba que coinciden.
- `make_data.py`, que creó el fichero y crea uno más grande cuando se le pide.
- `week.csv`, una semana de una caja nueva con huecos y un precio escrito en libras, y cuatro scripts que la leen: `show_types.py` (el tipo que cada herramienta da a cada columna), `dates.py`, `naive_sum.py` y `clean_sum.py`, para la lección del módulo sobre tipos y valores que faltan.

## Qué muestra

```bash
docker exec data python3 look.py
```

pandas lee el fichero en un DataFrame de 6.000 filas y 5 columnas.

```bash
docker exec data python3 compare.py
```

Agrupar por mostrador y sumar los peniques da Main hall 665060, Sports hall 399670 y Library 262910 en las tres herramientas, y la última línea es `all three agree`. Las herramientas listan los mostradores en órdenes distintos, y el orden de DuckDB puede cambiar de una ejecución a otra, así que la comprobación compara pares ordenados y nunca el orden en que salieron las líneas. `docker exec data python3 make_data.py 200000 big.csv` crea un fichero más grande del mismo tipo.

## En la plataforma

La plataforma da a cada estudiante su propia copia de un laboratorio, en el navegador, con un terminal al lado. El terminal no tiene Python, así que llega al del laboratorio con `docker exec data`.

**Para probarlo:** abre la [página de contenedores](https://mitsurutech.co.uk/container), busca este laboratorio en **Sample labs** y pulsa Start. Necesitas una cuenta gratuita.

**Para ponerlo como trabajo a una clase:**

1. En tu módulo, crea una tarea de tipo **Lab** y elige **In a GitHub repository**.
2. Indica `https://github.com/mitsurutech/lab-dataframes-lab` con la rama `main`. El archivo compose es el predeterminado, `compose.yaml`. Haz antes un fork del repositorio si quieres cambiarlo, por ejemplo para añadir un script con una pregunta tuya.
3. Publica. La copia de cada estudiante parte del commit que publicaste, así que un cambio posterior aquí no altera un laboratorio ya puesto.

**Qué pedir:** una pregunta propia (por ejemplo qué producto ingresó más en la Library) hecha con las tres herramientas, las tres respuestas y una frase sobre cómo comprobaron que coinciden. Nada se corrige automáticamente.

La [página del manual del laboratorio de dataframes](https://mitsurutech.co.uk/es/help/lab-dataframes-lab) y su [guía de laboratorios en contenedor](https://mitsurutech.co.uk/es/help/labs) cubren el resto. La lección básica que lo acompaña es [DataFrame Basics](https://mitsurutech.co.uk/es/resources/basics/dataframe-basics). ¿Aún sin cuenta de centro? [El primer año es gratis](https://mitsurutech.co.uk/es/pricing) hasta 50 estudiantes, y [registrarse](https://mitsurutech.co.uk/signup) solo pide una dirección de correo.

## En tu propio ordenador

Necesitas Docker con el plugin Compose.

```bash
docker compose up -d
docker compose exec data python3 compare.py
```

Elimínalo con `docker compose down`.

## Qué no funciona en un laboratorio

El laboratorio no tiene salida a internet, así que no se puede instalar ni descargar nada en él. **No se guarda nada**: parar el laboratorio borra cada fichero, así que un estudiante copia su trabajo antes de pararlo. El comentario al principio de `compose.yaml` dice qué es el laboratorio y qué hay que entregar.

## Comprobar el laboratorio

`test/check.sh` arranca el laboratorio como el ejecutor de la plataforma arranca cada servicio (todas las capacidades eliminadas, `no-new-privileges`, un límite de procesos, un límite de memoria y sin salida a internet) y después comprueba lo que promete esta página: los ficheros, las primeras filas, el primer vistazo de pandas exactamente, los totales de las tres herramientas (las líneas de Polars y DuckDB como un conjunto, ya que su orden cambia), `all three agree` y el fichero más grande. Necesita Docker y se ejecuta en cada push, que es la insignia de arriba.

```bash
test/check.sh
```

## Licencia

Esta obra tiene licencia [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es). Puedes compartirla y adaptarla para aprender y enseñar, siempre que cites a Mitsuru Technologies Ltd, no la uses con fines comerciales y compartas lo que hagas a partir de ella con la misma licencia. El texto completo está en el archivo `LICENSE`.

Las herramientas de la imagen conservan la licencia de sus propios proyectos: pandas BSD-3-Clause, Polars y DuckDB MIT, PyArrow Apache-2.0. El [repositorio de la imagen](https://github.com/mitsurutech/dataframes-python-image) lista cada paquete que contiene.

## Acerca de

Hecho por [Mitsuru Technologies](https://mitsurutech.co.uk/es) para la [plataforma de aprendizaje MitsuruTech](https://mitsurutech.co.uk/es/learning): Python, Java, Go, Node, SQL y Linux en el navegador para colegios e institutos, con laboratorios de contenedores, aplicaciones web desplegadas desde GitHub y cuestionarios que se corrigen solos. Prueba código sin cuenta en el [playground](https://mitsurutech.co.uk/playground).

Más laboratorios del mismo sitio: [lab-jupyter-data](https://github.com/mitsurutech/lab-jupyter-data), [lab-spark](https://github.com/mitsurutech/lab-spark), [lab-kafka](https://github.com/mitsurutech/lab-kafka), [lab-sysdesign-lab](https://github.com/mitsurutech/lab-sysdesign-lab).
