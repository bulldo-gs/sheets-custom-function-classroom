# ¿Cuántas tarjetas crea Anki con tres expresiones?

Preparas una clase de inglés para un equipo que trabaja en español. Quieres que el grupo reconozca tres instrucciones y que también pueda producir «Confirma la entrega» al ver su traducción. Cada fila de la hoja es una nota. La tercera celda decide si Anki crea además una tarjeta en sentido inverso.

1. Descarga [el ensayo con tres notas](ensayo.tsv). Para verlo en Google Sheets, abre una hoja vacía y elige **Archivo → Importar → Subir**. Usa el tabulador como separador. El archivo contiene tres filas de datos y ninguna cabecera.
2. En un perfil de prueba nuevo de Anki, importa el TSV. Selecciona el tipo **Basic (optional reversed card)** o su equivalente traducido. Asigna la columna 1 al anverso, la 2 al reverso y la 3 a **Add Reverse**, el campo que activa la tarjeta inversa. Comprueba que la tercera columna no esté asignada a etiquetas.
3. Antes de abrir el explorador de tarjetas, predice cuántas verás con la tercera celda vacía, con N y con Y.

| Anverso de la nota | Tercera celda | Preguntas que aparecen en el ensayo |
| --- | --- | --- |
| Adjunta el recibo. | Vacía | Adjunta el recibo. |
| Revisa el borrador. | N | Revisa el borrador. / Review the draft. |
| Confirma la entrega. | Y | Confirma la entrega. / Confirm the delivery. |

Anki 26.09.4 creó **tres notas y cinco tarjetas**. Tanto N como Y son texto y activan la inversa. Para preparar la clase, borra la N de la celda C2 y descarga la hoja como TSV. Abre otro perfil de prueba vacío e importa ese archivo o [el TSV corregido](clase.tsv) con las mismas asignaciones. Encontrarás cuatro tarjetas. Solo «Confirma la entrega» se pregunta en ambos sentidos. Estos pasos preparan material nuevo para el grupo.

[Taller de tarjetas en Google Sheets](https://bulldo.gs/demos/anki-guid/#sentido) · [Tipos de notas en el manual de Anki](https://docs.ankiweb.net/manual/getting-started)
