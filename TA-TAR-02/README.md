
# TA-TAR-02 — SUM

## Datos de identificación

| Campo | Información |
|---|---|
| Universidad | Universidad Técnica Estatal de Quevedo |
| Carrera | Ingeniería de Software |
| Asignatura | Ingeniería de Requerimientos (ISR-401) |
| Estudiante | Córdova Carreño Mayra Lucila |
| Docente | Dr. Gleiston Guerrero |
| Curso | 4to Software "A" |
| Modalidad | Individual |
| Dominio | 05 — Unidad educativa: matrícula y calificaciones |
| Fecha límite de commits | 16 de diciembre de 2026 |

## Descripción

El trabajo consiste en la priorización de requisitos de un Sistema de Gestión de Matrículas y Calificaciones para la Unidad Educativa San Carlos, mediante las técnicas MoSCoW, modelo Kano y votación ponderada.

## Estructura del directorio

```text
TA-TAR-02/
├── README.md
├── main.tex
├── main.pdf
├── referencias.bib
├── datos/
│   ├── calcular_resultados.py
│   ├── calculos_kano.csv
│   ├── calculos_spearman.csv
│   ├── calculos_votacion.csv
│   ├── respuestas_kano.csv
│   ├── respuestas_votacion.csv
│   ├── resumen_spearman.csv
│   ├── validacion_votacion.csv
│   └── votaciones_validas.csv
└── evidencias/
    └── MANIFIESTO.md
```

## Instrucciones de compilación

### Configuración

- Archivo principal: `main.tex`.
- Compilador: pdfLaTeX.
- Gestor bibliográfico: BibTeX.
- Estilo bibliográfico: IEEEtran.
- Archivo de referencias: `referencias.bib`.
- Archivo generado: `main.pdf`.
- Entorno de edición: Overleaf.

### Dependencias

El documento requiere una distribución de LaTeX, como TeX Live o MiKTeX, con los siguientes paquetes:

- inputenc
- fontenc
- babel
- lmodern
- microtype
- geometry
- xcolor
- array
- tabularx
- longtable
- booktabs
- graphicx
- float
- amsmath
- amssymb
- fancyhdr
- titlesec
- enumitem
- cite
- hyperref

También se requiere el estilo bibliográfico `IEEEtran.bst`.

### Compilación local

Desde el directorio `TA-TAR-02/`, ejecutar los siguientes comandos en el orden indicado:

```bash
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

El resultado de la compilación se encuentra en el archivo `main.pdf`.

### Compilación en Overleaf

1. Crear un proyecto en Overleaf.
2. Incorporar los archivos `main.tex` y `referencias.bib`.
3. Seleccionar pdfLaTeX como compilador.
4. Establecer `main.tex` como documento principal.
5. Recompilar y descargar el PDF generado.

## Datos y evidencias

La carpeta `datos/` contiene las respuestas originales de los cuestionarios y los archivos procesados.

- Modelo Kano: cinco participantes y ocho características evaluadas.
- Votación ponderada: once registros recibidos, cinco válidos y seis excluidos.
- Total de puntos de las votaciones válidas: 500.
- Correlación de Spearman: calculada mediante rangos promedio.

El archivo `evidencias/MANIFIESTO.md` registra los participantes mediante códigos, describe el tratamiento de los datos y contiene las huellas SHA-256 de los archivos.

## Reproducción de los cálculos

Se requiere Python 3. El procesamiento no utiliza bibliotecas externas.

Desde el directorio `TA-TAR-02/`, ejecutar:

```bash
python datos/calcular_resultados.py
```

El programa procesa las respuestas originales y regenera los archivos CSV correspondientes a Kano, votación ponderada y Spearman.

## Estado de avance

- [x] Contextualización del dominio.
- [x] Fundamentación teórica.
- [x] Catálogo de veinte requisitos.
- [x] Clasificación MoSCoW.
- [x] Aplicación del modelo Kano.
- [x] Aplicación de la votación ponderada.
- [x] Cálculos de Spearman.
- [x] Registro de datos y evidencias.
- [ ] Incorporación del análisis comparativo al informe.
- [ ] Priorización definitiva.
- [ ] Conclusiones.
- [ ] Declaración de uso de inteligencia artificial.
- [ ] Verificación final del documento.

## Informe

[Consultar el PDF del informe](main.pdf)
