"""Reproduce los CSV de resultados de TA-TAR-02 usando Python 3."""
from pathlib import Path
import csv
import math
import re
from collections import Counter

D = Path(__file__).resolve().parent
def leer(nombre):
    with (D / nombre).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.reader(f))

def escribir(nombre, encabezado, filas):
    with (D / nombre).open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(encabezado)
        w.writerows(filas)

def codigo(s):
    return re.sub(r"^P-?(\d{2})$", r"P-\1", s.strip().upper())

participantes = [f"P-{i:02d}" for i in range(1, 6)]
kano = leer("respuestas_kano.csv")
usuarios = {codigo(r[2]): r for r in kano[1:] if r[1] == "Sí"}
assert sorted(usuarios) == participantes and len(kano[1:]) == 5
opciones = ["Me gusta.", "Espero que sea así.", "Me es indiferente.", "Puedo tolerarlo.", "No me gusta."]
matriz = ["QAAAO", "RIIIM", "RIIIM", "RIIIM", "RRRRQ"]
categorias = "MOAIRQ"
requisitos_kano = ["RF-07", "RF-08", "RF-10", "RF-11", "RF-12", "RC-01", "RC-05", "RC-08"]
filas_kano = []
for n, req in enumerate(requisitos_kano):
    clasificaciones = [matriz[opciones.index(usuarios[p][4+2*n])][opciones.index(usuarios[p][5+2*n])] for p in participantes]
    frec = Counter(clasificaciones)
    # Mayor frecuencia; si empatan categorías sustantivas, M > O > A > I.
    # En estos datos no existe empate con R o Q.
    final = max(categorias, key=lambda c: frec[c])
    filas_kano.append([f"K-{n+1:02d}", req, *clasificaciones, *[frec[c] for c in categorias], final])
escribir("calculos_kano.csv", ["caracteristica", "requisito", *participantes, *categorias, "categoria_final"], filas_kano)

voto = leer("respuestas_votacion.csv")
ids = [x.split(" — ")[0] for x in voto[0][3:]]
validas = {}
control = []
for n, r in enumerate(voto[1:], 1):
    p = codigo(r[2])
    valores = list(map(int, r[3:]))
    total = sum(valores)
    valido = r[1] == "Sí" and p in participantes and len(valores) == 20 and all(0 <= v <= 100 for v in valores) and total == 100
    if valido:
        assert p not in validas, f"Más de una votación válida de {p}"
        validas[p] = valores
    control.append([n, p, total, "Incluida" if valido else "Excluida", "Suma de 100 puntos" if valido else "Suma distinta de 100 puntos"])
assert sorted(validas) == participantes and len(control) == 11
escribir("validacion_votacion.csv", ["registro", "participante", "total_puntos", "estado", "motivo"], control)
escribir("votaciones_validas.csv", ["participante", *ids, "total"], [[p, *validas[p], sum(validas[p])] for p in participantes])
totales = [sum(validas[p][i] for p in participantes) for i in range(20)]
assert sum(totales) == 500
def rangos_desc(valores):
    return [1 + sum(y > x for y in valores) + (sum(y == x for y in valores)-1)/2 for x in valores]
rv = rangos_desc(totales)
orden = sorted(range(20), key=lambda i: (-totales[i], ids[i]))
escribir("calculos_votacion.csv", ["requisito", *participantes, "total", "porcentaje", "rango_promedio"],
    [[ids[i], *[validas[p][i] for p in participantes], totales[i], round(totales[i]/5, 2), rv[i]] for i in orden])

# Clasificación MoSCoW del catálogo de main.tex (apartado 6).
moscow = ["M","M","M","S","M","M","M","C","M","M","S","M","S","S","W","M","M","S","S","M"]
rm = rangos_desc([{"M":4,"S":3,"C":2,"W":1}[x] for x in moscow])
prom_m = sum(rm)/len(ids)
prom_v = sum(rv)/len(ids)
filas = []
for i, req in enumerate(ids):
    a,b = rm[i]-prom_m,rv[i]-prom_v
    filas.append([req, moscow[i], totales[i], rm[i],rv[i],a,b,a*b,a*a,b*b])
escribir("calculos_spearman.csv", ["requisito","moscow","puntos_votacion","rango_moscow","rango_votacion","desviacion_moscow","desviacion_votacion","producto_desviaciones","cuadrado_moscow","cuadrado_votacion"],filas)
num,sm,sv=(sum(r[i] for r in filas) for i in [7,8,9])
rho=num/math.sqrt(sm*sv)
escribir("resumen_spearman.csv",["n","media_moscow","media_votacion","suma_productos","suma_cuadrados_moscow","suma_cuadrados_votacion","rho"],[[len(ids),prom_m,prom_v,num,sm,sv,rho]])
print(f"Kano: {len(usuarios)} participantes; votación: {len(validas)} válidas, {len(control)-len(validas)} excluidas; total: {sum(totales)}; Spearman: {rho:.8f}")
