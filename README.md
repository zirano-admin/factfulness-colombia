# Factfulness Colombia

Datos abiertos y verificables sobre cómo ha cambiado Colombia: en qué ha avanzado, en qué ha retrocedido y qué han hecho los países que lograron un desarrollo humano alto y sostenible.

Este repositorio guarda las fuentes y los datos de cada historia que se publica en LinkedIn y X, para que cualquiera pueda revisar de dónde sale cada cifra, repetir los cálculos y proponer correcciones.

## Cómo funciona cada historia

El proyecto sigue la forma de trabajar de Hans Rosling, autor de *Factfulness* (2018) y cofundador de [Gapminder](https://www.gapminder.org). El nombre del repositorio es un homenaje a ese libro; el proyecto no está vinculado a Gapminder ni a la familia Rosling.

1. **Primero la pregunta.** El lunes se publica una encuesta de tres opciones, por ejemplo: "¿Qué pasó con la mortalidad infantil en Colombia desde 1990? Bajó a la mitad, se mantuvo o subió".
2. **Después el dato.** El jueves se publica la respuesta con los datos y se compara con lo que votó la gente.
3. **Todo queda aquí.** Las fuentes, los datos y las notas de cada historia quedan en la carpeta [`historias/`](historias/).

## Principios

- **Tendencias largas, no fotos.** Series desde 1990 siempre que existan.
- **Comparaciones justas.** Colombia frente a países que tenían su mismo ingreso, y regiones en vez de un solo promedio.
- **Cada cifra con su fuente.** Enlace, fecha de consulta y método.
- **Lo que no se mide se dice.** Si falta un dato, se usa un sustituto declarado y se recomienda medirlo.
- **Lenguaje cotidiano.** Que lo entienda cualquier persona desde el celular.

La metodología completa está en [`metodologia/`](metodologia/).

## Nota de transparencia

Nadie mira los datos desde ninguna parte. El autor tiene una hipótesis sobre qué explica el progreso de los países y la declara en la [metodología](metodologia/2026-12-09-metodologia-v1.md#hipótesis-declarada-y-cómo-se-controla), junto con lo que la contradiría. Para que esa hipótesis no decida los resultados:

- Las preguntas, los indicadores y los criterios para elegir países de comparación se publican **antes** de analizar los datos, con fecha, y no se cambian para que un resultado salga mejor.
- Se muestran otras explicaciones posibles al lado, y los casos que no encajan con el mismo cuidado que los que sí.
- Se distingue lo que un gráfico muestra de lo que no: correlación no es causalidad.
- Personas de otras corrientes de pensamiento revisan el material y sus objeciones se registran.

El objetivo es que cada quien saque sus propias conclusiones con los mismos datos.

## Estructura

```
metodologia/   Marco, indicadores y criterios, con fecha de aprobación
historias/     Una carpeta por historia: fuentes, datos y notas
```

## Correcciones

Si encuentras un error, abre un [issue](../../issues) indicando la cifra, la historia y la fuente que la contradice. Las correcciones se publican en las `notas.md` de la historia y en la misma publicación de redes donde apareció el dato.

## Licencia

El contenido de este repositorio (textos, datos procesados y gráficos) se publica con la licencia [Creative Commons Atribución 4.0 Internacional (CC BY 4.0)](LICENSE): puedes copiarlo, adaptarlo y reutilizarlo, incluso con fines comerciales, citando la fuente así:

> Factfulness Colombia, https://github.com/zirano-admin/factfulness-colombia

Los datos originales conservan la licencia de su fuente (DANE, Banco Mundial, Our World in Data y otras), indicada en el `fuentes.md` de cada historia.
