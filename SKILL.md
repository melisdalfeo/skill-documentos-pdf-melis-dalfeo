---
name: documentos-pdf-melis-dalfeo
description: >-
  Crear o revisar documentos PDF profesionales de Melis D’Alfeo (Soluciones Tecnológicas): papers técnicos, informes de trabajo, auditorías, documentación institucional, propuestas, presupuestos, comparativas, informes de implementación y fichas de proyectos. Usar el diseño corporativo negro, marfil, beige y bronce, con recursos de marca originales, encabezados, tarjetas, tablas, capturas y gráficos verificables. Entregar PDFs reales con texto seleccionable, visuales y listos para compartir.
---

# Documentos PDF Melis D’Alfeo

Diseñar documentos claros, modernos, legibles desde el teléfono e imprimibles. No limitar el formato a presupuestos ni convertir todos los informes en diapositivas. Aplicar la skill `marca-melis-dalfeo` cuando esté disponible; el paquete trae logos y Open Sans originales para ser portable. Aplicar la skill del contenido (medición, presupuesto, documentación técnica, etc.) sin trasladar otra marca ni condiciones ajenas.

## Flujo de trabajo

1. Determinar destinatario, propósito, título, fecha, alcance y datos confirmados. Si es una revisión, inspeccionar el archivo vigente y conservar lo no modificado. Distinguir hechos verificados, informados por terceros, estimaciones y pendientes. No inventar precios, trabajo realizado, compatibilidad ni conclusiones.
2. Elegir la estructura descrita en [references/formatos.md](references/formatos.md). A4 vertical por defecto; formato horizontal 16:9 si es presentación o informe publicitario según la metodología aprobada. No imponer estructura comercial a un paper.
3. Usar la identidad descrita en [references/diseno.md](references/diseno.md). Conservar jerarquía, tipografía, logo, márgenes y paleta. Personalizar por marca del cliente cuando se pida, sin confundir autoría.
4. Generar el PDF con texto seleccionable, enlaces clicables y recursos locales. Preferir `scripts/render.py` para documentos A4/16:9 de bloques; adaptar cuando haga falta diagramación científica o una plantilla aprobada específica. Ver [references/motor.md](references/motor.md) para esquema JSON, comandos y ejemplos. Mantener los archivos fuente editables fuera de la skill; no guardar datos reales en sus ejemplos.
5. Verificar importes, unidades, periodos, fuentes, fechas, estado y límites. Para presupuestos, separar opciones excluyentes y calcular importes con Decimal. Para informes técnicos, diferenciar pruebas de hechos reportados. Para papers, incluir metodología, resultados, limitaciones y fuentes verificadas; no inventar citas. Para capturas y gráficos, usar datos y visuales reales o indicar expresamente que son ilustrativos.
6. Renderizar todas las páginas con Poppler (pdftoppm), revisarlas visualmente, verificar extracción de texto con pdftotext o equivalente, enlaces y cantidades. Corregir desbordamientos, páginas vacías, baja legibilidad y cortes incómodos antes de entregar. Entregar PDF, no solo vista previa. No enviar a terceros ni publicar sin autorización.

## Recursos

- `assets/`: logos oficiales beige/negro y fuentes Open Sans con licencia y procedencia.
- `scripts/render.py`: motor reproducible JSON → PDF, con encabezado negro, pie institucional, tarjetas, textos, tablas e imágenes, y paginación.
- `references/formatos.md`: estructuras por documento.
- `references/diseno.md`: sistema visual y control de calidad.
- `references/motor.md`: formato de entrada y ejemplos.
