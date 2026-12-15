# TA-TAR-02 — SUM

## Datos de identificación

| Dato | Información |
|---|---|
| Asignatura | Ingeniería de Requerimientos (ISR-401) |
| Curso | 4to Software "A" |
| Docente | Dr. Gleiston Guerrero |
| Estudiante | Córdova Carreño Mayra Lucila |
| Modalidad | Individual |
| Carácter | Sumativo |
| Dominio asignado | 05 - Unidad educativa: matrícula y calificaciones |
| Fecha límite de commits | 16 de diciembre de 2026, 23:59 |

## Descripción

Trabajo individual de priorización de requisitos mediante las técnicas MoSCoW, modelo Kano y votación ponderada, aplicado al dominio de una unidad educativa en los procesos de matrícula y calificaciones.

## Instrucciones de compilación

### Configuración

- Archivo principal: `main.tex`.
- Compilador: pdfLaTeX.
- Motor bibliográfico: BibTeX.
- Estilo bibliográfico: IEEEtran.
- Archivo bibliográfico: `referencias.bib`.

### Dependencias

El documento requiere los siguientes paquetes de LaTeX:

- inputenc, fontenc, babel, lmodern y microtype.
- geometry, xcolor, array, tabularx y longtable.
- booktabs, graphicx y float.
- amsmath y amssymb.
- fancyhdr, titlesec y enumitem.
- cite e hyperref.

### Compilación local

Ejecutar los siguientes comandos desde la carpeta
TA-TAR-02, en el orden indicado:

```bash
pdflatex -halt-on-error main.tex
bibtex main
pdflatex -halt-on-error main.tex
pdflatex -halt-on-error main.tex
```

### Compilación en Overleaf

1. Crear un proyecto e incorporar main.tex y referencias.bib.
2. Seleccionar main.tex como documento principal.
3. Seleccionar pdfLaTeX como compilador.
4. Recompilar el proyecto.
5. Descargar el documento generado como main.pdf.

El archivo main.pdf deberá corresponder a la versión
actualizada del código fuente del repositorio.
