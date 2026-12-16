# MANIFIESTO DE EVIDENCIAS — TA-TAR-02

**Actividad:** Priorización de requisitos con MoSCoW, Kano y votación ponderada.
**Dominio:** Sistema de Gestión de Matrículas y Calificaciones de la Unidad Educativa San Carlos.
**Responsable de la actividad:** Mayra Lucila Córdova Carreño.
**Fecha de recolección:** 15 de diciembre de 2026 (GMT-5).

## 1. Registro de participantes

Los códigos fueron asignados para relacionar ambas encuestas sin identificar nominalmente a los participantes. Los roles se transcriben tal como fueron seleccionados en el cuestionario Kano.

| Código | Rol declarado | Consentimiento Kano | Votación válida |
|---|---|---|---|
| P-01 | Representante de familia | Sí | Sí |
| P-02 | Representante de familia | Sí | Sí |
| P-03 | Docente y personal de secretaría | Sí | Sí |
| P-04 | Docente | Sí | Sí |
| P-05 | Docente y personal de secretaría | Sí | Sí |

Los registros P-03 y P-05 seleccionaron la misma categoría de rol combinado; este dato corresponde a la autodeclaración del formulario y no certifica que ambos ocupen un cargo de secretaría.
No se incluyen nombres, correos ni datos de contacto de los participantes.

## 2. Instrumentos y validación

- **Kano:** cinco respuestas completas, ocho características, 16 preguntas funcionales y disfuncionales. Se normalizó el código P03 a P-03 exclusivamente para los cálculos.
- **Votación ponderada:** once registros obtenidos; cinco válidos (cada uno suma 100 puntos) y seis excluidos porque superaban los 100 puntos. El conjunto válido suma 500 puntos.
- Los CSV originales son copias byte a byte de los archivos exportados de Google Forms (sin cambiar respuestas ni marcas temporales).
- La clasificación Kano se obtiene con la matriz funcional/disfuncional; los empates entre categorías sustantivas se resuelven con M > O > A > I.
- Para Spearman se usan rangos promedio en los empates y la correlación de Pearson entre rangos.

## 3. Inventario y huellas SHA-256

| Archivo | Descripción | SHA-256 |
|---|---|---|
| `datos/calcular_resultados.py` | Script reproducible de procesamiento | `916bf0c23ceb390ed89b890965a32909630af34f4d47f25156a671b90577a595` |
| `datos/calculos_kano.csv` | Clasificaciones individuales y frecuencias | `66d424051f23731ae1b3bfa47d1f10c57bd084059ab6258b67c22663ef9cd448` |
| `datos/calculos_spearman.csv` | Cálculo de rangos y componentes de correlación | `f3c7d8fbce00b518ddddde808ff3d28bd0030f10a50cadd52acece7f635d9648` |
| `datos/calculos_votacion.csv` | Puntuación, porcentaje y rango por requisito | `8f35548ed10f69ce2345b10dee24ce48b1bd7e8bc2f5acb1c1850764f6a6a1f9` |
| `datos/respuestas_kano.csv` | Exportación original de Kano | `d6b73b70947bd8b68c603235e5ad10d8fee15759d48f029549a3b46f25627ae4` |
| `datos/respuestas_votacion.csv` | Exportación original de votación; 11 registros | `a8b91bb87266356d333912d9ae39bbefbf118ff67a18838d489b94570d81fcf1` |
| `datos/resumen_spearman.csv` | Resumen numérico de Spearman | `7facf367b439fc5cead8333491367f1131200e2356347a4e6566cdf3ba8b6e1b` |
| `datos/validacion_votacion.csv` | Control de aceptación y exclusión | `2dea1c9f6aaaa1955725590c51a6ad08948a915b8db6338f9c327b3dfe7f7f97` |
| `datos/votaciones_validas.csv` | Cinco votaciones aceptadas | `07345c273615a21feff8331cea4c9e3cac54592d7e546655a2486de61e67e3eb` |

## 4. Reproducción de cálculos

Desde la carpeta TA-TAR-02, ejecutar con Python 3 (sin dependencias externas):

```bash
python datos/calcular_resultados.py
```

El programa lee los dos CSV originales y regenera los archivos de resultados. Verifica los cinco códigos, los 500 puntos válidos y la exclusión de seis registros. El coeficiente resultante es aproximadamente 0,17647134.
