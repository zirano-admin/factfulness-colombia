# Guion del video (56 segundos, vertical 9:16)

El video funciona sin sonido: todo el mensaje está en pantalla, porque la mayoría lo ve en silencio. Si se quiere voz, este es el texto para grabar encima, al ritmo de cada escena.

| Tiempo | En pantalla | Voz (opcional) |
| --- | --- | --- |
| 0 a 6 s | Pregunta: de cada 10 personas que trabajan, ¿cuántas ganan un mínimo o menos? | Esta semana se negocia el salario mínimo. Antes de opinar, una pregunta: de cada 10 personas que trabajan en Colombia, ¿cuántas ganan un mínimo o menos? |
| 6 a 15 s | El número sube hasta 6 y se llenan 6 de 10 figuras | Según el DANE, unas 6 de cada 10. |
| 15 a 25 s | Barras: menos de 1 mínimo 48,9; 1 mínimo 10,3; más de 1 a 2, 26,1; más de 2 a 3, 6,8; más de 3, 6,7 | Casi la mitad gana menos de un mínimo. Solo 13 de cada 100 ganan más de dos. |
| 25 a 33 s | Barra partida 63 / 37 | Y de quienes ganan menos del mínimo, 6 de cada 10 trabajan por su cuenta. A ellos el decreto no les fija el ingreso. |
| 33 a 42 s | 2025 suma 59, 2026 suma 58 | Las cifras de 2026 están en debate, pero si sumamos a quienes ganan un mínimo o menos, casi no cambian. |
| 42 a 51 s | Dos lecturas | El dato no dice cuánto debe subir el mínimo. Para unos, el mínimo está alto frente a lo que produce el trabajador típico. Para otros, el trabajo paga poco. Lo que sí muestra es a cuántos les toca de cerca. |
| 51 a 56 s | Fuente y enlace al repositorio | Fuente: DANE. Datos y método en nuestro repositorio. Cada lunes, una pregunta; cada jueves, el dato. |

Para regenerar el video: `node video.js video.html video-salario-minimo.mp4 30` (necesita Playwright y ffmpeg).
