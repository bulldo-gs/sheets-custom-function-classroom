# Lectura visual de hojas de cálculo en Anki

Tres tarjetas en español para practicar coordenadas, sumar una columna y distinguir un cero de un dato pendiente. Las ilustraciones y la licencia viajan dentro del mazo. El alumnado puede estudiar sin conexión en Anki de escritorio.

**Para empezar**, [descarga el mazo actualizado](https://github.com/bulldo-gs/sheets-custom-function-classroom/releases/download/anki-lectura-visual-v2/lectura-visual-2.apkg) e impórtalo con **Archivo → Importar**. Mantén desmarcada la importación del progreso de aprendizaje. Una persona que empieza recibe tres tarjetas nuevas.

## Ensayar una corrección con la clase

1. En un perfil de práctica vacío, importa la [primera edición](https://github.com/bulldo-gs/sheets-custom-function-classroom/releases/download/anki-lectura-visual-v2/lectura-visual-1.apkg). Repasa «¿Qué celda está marcada?» y responde. La primera figura señala B3.
2. En **Explorar**, abre la información de esa tarjeta y anota su identificador, vencimiento y número de repasos.
3. Importa el mazo actualizado en ese mismo perfil. La figura señala C3, donde hay tres talleres. Comprueba que la tarjeta conserva el identificador, el vencimiento y el repaso. Las otras dos preguntas siguen iguales.

## Preparar la siguiente edición

Abre el [registro docente](registro-docente.tsv) en Google Sheets. Al importar, elige tabulación y conserva el GUID como texto. El registro documenta las tres notas con la pregunta, la respuesta, el nombre del archivo y el texto alternativo. La carpeta [media](media/) contiene los cuatro dibujos originales de las dos ediciones.

Edita tu **copia docente** del mazo en Anki. En **Explorar**, busca la clave de la nota que quieres actualizar. Cambia su respuesta y sustituye el dibujo en el campo **Figura**. Usa un nombre de archivo nuevo para una ilustración nueva. Conserva la nota y el tipo de nota. Exporta el mazo con el material multimedia incluido y el progreso de estudio desactivado. Si creas otra nota desde cero, Anki le asignará otra identidad y comenzará sin los repasos de la anterior.

El registro de Google Sheets se puede editar sin tocar el mazo del alumnado. Los cambios llegan cuando exportas la nueva edición desde Anki y cada alumno la importa. [Prueba con una nota y su GUID](https://bulldo.gs/demos/anki-guid/).

El mazo, los dibujos y el registro son originales de bulldo.gs y se distribuyen bajo la [licencia MIT](../LICENSE).
