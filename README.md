# Documentos PDF Melis D’Alfeo

Skill portable para generar presupuestos, informes técnicos, papers, auditorías, propuestas y documentación institucional con la identidad visual de Melis D’Alfeo · Soluciones Tecnológicas.

## Uso con agentes

La entrada es [SKILL.md](SKILL.md). Incorporá este directorio a las skills de tu agente; incluye el motor y sus recursos. Pedile que genere un documento a partir de información confirmada y revise todas las páginas.

## Generar sin IA

Requiere Python 3 y ReportLab:

```bash
python -m pip install -r requirements.txt
python scripts/render.py examples/cotizacion.json ejemplo.pdf
python scripts/render.py examples/informe.json informe.pdf
```

El esquema JSON está en [references/motor.md](references/motor.md). Los ejemplos son ficticios y no tienen validez comercial. Los PDF se generan localmente, sin conexión a servicios de terceros. Para revisar: Poppler o un lector PDF.

## Identidad y recursos

El paquete incluye los logotipos oficiales y fuentes Open Sans. Los recursos de marca corresponden a Melis D’Alfeo; su publicación no implica autorización para hacerse pasar por la empresa. La licencia y procedencia de las fuentes se incluyen en `assets/`.

[Melis D’Alfeo](https://melisdalfeo.com/)
