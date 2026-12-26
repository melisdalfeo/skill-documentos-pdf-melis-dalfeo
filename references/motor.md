# Motor PDF de bloques

Dependencias: Python 3, reportlab; para revisar, Poppler. Fuentes y logotipos se resuelven desde la carpeta del script. Uso:

```bash
python scripts/render.py contenido.json salida.pdf
pdftoppm -png -r 120 salida.pdf revision
pdftotext -layout salida.pdf -
```

Entrada JSON UTF-8: `tipo`, `titulo`, `fecha`, opcional `subtitulo`, `cliente`, `formato` (`a4` por defecto o `16:9`), `pie`, y lista `bloques`. Cada bloque admite:

- `{"tipo":"seccion","texto":"Objetivo"}`
- `{"tipo":"texto","texto":"Descripción."}`
- `{"tipo":"lista","items":["Punto uno","Punto dos"]}`
- `{"tipo":"tarjeta","etiqueta":"OPCIÓN 01","titulo":"Instalación","detalle":"Alcance","items":[{"concepto":"Mano de obra","importe":"45000.00"}],"moneda":"ARS"}`: calcula total automáticamente, no sumar tarjetas entre sí. Si no tiene items, puede llevar `valor` (métrica sin cálculo).
- `{"tipo":"tabla","encabezados":["Campo","Estado"],"filas":[["Prueba","OK"]]}`
- `{"tipo":"imagen","ruta":"captura.png","leyenda":"Captura real de la comprobación"}`: imagen relativa al JSON o absoluta. Mantiene proporción.
- `{"tipo":"nota","titulo":"Importante","texto":"Dependencias del plazo."}`
- `{"tipo":"fuente","texto":"Documentación oficial","url":"https://example.com/"}`: enlaza texto a una URL confirmada.
- `{"tipo":"salto"}`: fuerza una página nueva; usar solo cuando aporte.

El script es un punto de partida; adaptar el documento si el orden o la visualización requiere otra composición. No inventar datos para satisfacer un esquema. Ejemplo ficticio:

```json
{"tipo":"PRESUPUESTO","titulo":"Actualización de equipo","cliente":"Cliente de ejemplo","fecha":"25/12/2026","subtitulo":"Ejemplo de formato, sin validez comercial","bloques":[{"tipo":"seccion","texto":"Alternativas"},{"tipo":"tarjeta","etiqueta":"OPCIÓN 01","titulo":"Cambio de disco","detalle":"SSD SATA","items":[{"concepto":"Hardware","importe":"70000"},{"concepto":"Servicio","importe":"45000"}],"moneda":"ARS"},{"tipo":"tarjeta","etiqueta":"OPCIÓN 02","titulo":"Solo instalación","items":[{"concepto":"Servicio","importe":"45000"}],"moneda":"ARS"},{"tipo":"nota","titulo":"Condiciones","texto":"Precio de ejemplo. Plazo a confirmar."}]}
```
