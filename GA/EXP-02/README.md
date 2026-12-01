# GA-EXP-02 - FORM

## Informe de coevaluación de exposiciones

**Universidad:** Universidad Técnica Estatal de Quevedo (UTEQ)  
**Facultad:** Ciencias de la Computación  
**Carrera:** Ingeniería de Software  
**Asignatura:** Ingeniería de Requerimientos (ISR-401)  
**Estudiante:** Córdova Carreño Mayra Lucila  
**Equipo evaluador:** CES  
**Modalidad:** Individual  
**Actividad evaluada:** GA-SUM-02 (EXP-1)  
**Fecha:** 1 de diciembre de 2026  

---

## 1. Descripción

Este directorio reúne los informes individuales de
coevaluación correspondientes a las exposiciones
del primer corte de la asignatura de Ingeniería
de Requerimientos.

La evaluación se fundamenta en las observaciones
realizadas durante las exposiciones y en el material
de presentación disponible de los equipos evaluados.

## 2. Equipos evaluados

| Equipo | Tema | Informe PDF | Código fuente |
|---|---|---|---|
| AALM | TraceCloud: Gestión y trazabilidad de requisitos de software | [PDF](AALM/main.pdf) | [LaTeX](AALM/main.tex) |
| BCCH | IA generativa como apoyo a la elicitación | [PDF](BCCH/main.pdf) | [LaTeX](BCCH/main.tex) |
| FNR | Demostración con StrictDoc sobre el PFC Pauly Creative's Craft | [PDF](FNR/main.pdf) | [LaTeX](FNR/main.tex) |

## 3. Estructura del directorio

```text
GA/EXP-02/
├── AALM/
│   ├── main.tex
│   └── main.pdf
├── BCCH/
│   ├── main.tex
│   └── main.pdf
├── FNR/
│   ├── main.tex
│   └── main.pdf
└── README.md
```

## 4. Criterios de evaluación

| Dimensión | Criterio | Peso |
|---|---|---:|
| D1 | Cumplimiento de la guía | 10 % |
| D2 | Fundamentación conceptual | 20 % |
| D3 | Desarrollo técnico | 15 % |
| D4 | Análisis y recomendación | 20 % |
| D5 | Comunicación oral y visual | 25 % |
| D6 | Fuentes y créditos | 10 % |
| | **Total** | **100 %** |

Cada dimensión se evalúa mediante una escala
de niveles de 0 a 4, conforme a la guía de la
actividad.

## 5. Contenido de los informes

Cada informe contiene las siguientes secciones:

- S1. Identificación.
- S2. Registro de indicadores y evidencias.
- S3. Nota sugerida y cálculo ponderado.
- S4. Retroalimentación constructiva.

## 6. Consideraciones de la evaluación

- Se excluye al equipo CES por corresponder al
  equipo de la evaluadora.
- Los tiempos de exposición registrados son
  aproximados.
- No se realizaron preguntas técnicas por parte
  del docente.
- La evaluación del equipo BCCH se fundamenta
  en las observaciones realizadas durante la
  exposición, debido a que no se dispone de sus
  diapositivas.

## 7. Instrucciones de compilación

Los informes fueron desarrollados en LaTeX y pueden
compilarse de manera independiente mediante pdfLaTeX.

### 7.1. Requisitos previos

Para realizar la compilación local se requiere:

- Una distribución de LaTeX, como MiKTeX o TeX Live.
- Un editor de texto o editor especializado en LaTeX.
- Los paquetes de LaTeX declarados en cada archivo `main.tex`.

### 7.2. Compilación mediante Overleaf

1. Acceder a https://www.overleaf.com/.
2. Crear un nuevo proyecto en blanco.
3. Cargar el archivo `main.tex` del equipo correspondiente.
4. Seleccionar pdfLaTeX como compilador.
5. Presionar el botón **Recompile**.
6. Descargar el documento PDF generado.

Este procedimiento debe realizarse de manera independiente
para cada uno de los tres informes.

### 7.3. Compilación local mediante terminal

Clonar el repositorio mediante el siguiente comando:

```bash
git clone https://github.com/mcordovac2/ISR401-CordovaMayra.git
```

Acceder al directorio de la actividad:

```bash
cd ISR401-CordovaMayra/GA/EXP-02
```

#### Informe AALM

```bash
cd AALM
pdflatex main.tex
pdflatex main.tex
cd ..
```

#### Informe BCCH

```bash
cd BCCH
pdflatex main.tex
pdflatex main.tex
cd ..
```

#### Informe FNR

```bash
cd FNR
pdflatex main.tex
pdflatex main.tex
cd ..
```

La segunda compilación permite actualizar las referencias
internas y la numeración del documento, cuando corresponda.

### 7.4. Resultado de la compilación

Al finalizar el proceso, se genera un archivo `main.pdf`
dentro de la carpeta correspondiente a cada equipo.

Los documentos compilados también se encuentran disponibles
directamente en el repositorio:

- [Informe AALM](AALM/main.pdf)
- [Informe BCCH](BCCH/main.pdf)
- [Informe FNR](FNR/main.pdf)

No es necesario compilar los archivos fuente para consultar
los informes en formato PDF.
