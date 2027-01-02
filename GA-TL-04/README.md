
# GA-TL-04 — FORM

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
| Apertura | 28 de diciembre de 2026 |
| Cierre en el SGA | 2 de enero de 2027, 23:59 |
| Plazo ampliado para commits | 4 de enero de 2027, 23:59 |

## Tema

Taller: atributos y estructura del ERS según IEEE 29148.

## Caso de estudio

Sistema de gestión de inventarios de Agroinsumos La Guaba (SIGUABA).

## Objetivo

Analizar la estructura del ERS, especificar requisitos con sus atributos, cuantificar requisitos no funcionales y aplicar los patrones de sintaxis EARS.

## Contenido

- Análisis de las secciones del ERS según IEEE 29148:2018.
- Especificación de tres requisitos funcionales con ocho atributos.
- Cuantificación de dos requisitos no funcionales según ISO/IEC 25010:2023.
- Redacción de dos requisitos mediante sintaxis EARS.
- Identificación de fuentes, conflictos y aspectos pendientes de confirmación.

## Estructura del directorio

```text
GA-TL-04/
├── README.md
├── main.tex
└── main.pdf
```

## Instrucciones de compilación

### Compilador

pdfLaTeX, mediante TeX Live, MiKTeX u Overleaf.

### Archivo principal

`main.tex`

### Dependencias LaTeX

- inputenc
- fontenc
- babel
- lmodern
- geometry
- array
- tabularx
- booktabs
- amsmath
- xcolor
- fancyhdr
- titlesec
- microtype
- hyperref

### Compilación local

Clonar el repositorio:

```bash
git clone https://github.com/mcordovac2/ISR401-CordovaMayra.git
cd ISR401-CordovaMayra/GA-TL-04
```

Ejecutar:

```bash
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

El archivo resultante será `main.pdf`.

### Compilación en Overleaf

1. Crear un proyecto en blanco.
2. Cargar el archivo `main.tex`.
3. Seleccionar pdfLaTeX como compilador.
4. Compilar el documento.
5. Descargar el PDF generado.

## Referencias principales

- ISO/IEC/IEEE 29148:2018.
- ISO/IEC 25010:2023.
- Easy Approach to Requirements Syntax (EARS).
- Caso de estudio GA-TL-04 proporcionado por el docente.

## Control de plazos

La entrega del enlace del repositorio en el SGA corresponde al 2 de enero de 2027, a las 23:59.

El docente autorizó la ampliación del plazo de commits hasta el 4 de enero de 2027, a las 23:59.
