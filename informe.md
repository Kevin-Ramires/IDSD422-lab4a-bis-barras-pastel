# Informe — Barras y pastel: reporte para gerencia (Práctica 4a-bis)

**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence (kevin Chushig)· **Fecha:** 10/12/2026
**Repositorio:** https://github.com/Kevin-Ramires/IDSD422-lab4a-bis-barras-pastel · 
**Código:** scripts/practica_barras_pastel.py

## Resumen ejecutivo

Se compararon las ventas de 5 sucursales durante 56 días (280 registros) contando la misma categoría de dos formas: por **días** y por **dólares**. En base días, Sierra concentra el 60 % de los registros porque tiene 3 sucursales frente a 2 de Costa; sin embargo, en base dólares Costa vende más por día ($2.212,36 frente a $1.588,05). La decisión que permite este reporte es no evaluar regiones por cobertura, sino por venta media por día y por sucursal.

## 1. Tablas de frecuencia

### Por región

| Región | Frecuencia absoluta | Frecuencia relativa |
|---|---:|---:|
| Sierra | 168 | 0,60 |
| Costa | 112 | 0,40 |
| **Total** | **280** | **1,00** |

### Por sucursal

| Sucursal | Frecuencia absoluta | Frecuencia relativa |
|---|---:|---:|
| Quito Norte | 56 | 0,20 |
| Quito Sur | 56 | 0,20 |
| Guayaquil Centro | 56 | 0,20 |
| Guayaquil Norte | 56 | 0,20 |
| Cuenca | 56 | 0,20 |
| **Total** | **280** | **1,00** |

Las frecuencias absolutas suman 280 y las relativas 1,00. La frecuencia de días mide cobertura (cuántos registros aporta cada categoría), pero **no** mide cuánto se vende: Sierra tiene más días solo porque tiene una sucursal más.

## 2. Barras de días

<img src="figuras/barras_dias_region.png" width="520" alt="Barras de días por región">

**Figura 1.** En base días, Sierra registra 168 días (60 %) frente a 112 (40 %) de Costa. El gráfico aplica título descriptivo, eje con unidad «Días registrados» y escala desde cero, por lo que la altura de cada barra es proporcional a su frecuencia.

<img src="figuras/barras_dias_sucursal.png" width="520" alt="Barras de días por sucursal">

**Figura 2.** Las cinco sucursales aportan exactamente 56 días (20 %) cada una: la cobertura es idéntica y, por tanto, comparable. Se usan barras horizontales para que los nombres de las sucursales se lean sin rotación, con escala desde cero.

## 3. Días vs. volumen

| Región | Días | % días | Ventas (USD) | % volumen | Venta media por día (USD) |
|---|---:|---:|---:|---:|---:|
| Sierra | 168 | 60,0 | 266.792 | 51,8 | 1.588,05 |
| Costa | 112 | 40,0 | 247.784 | 48,2 | 2.212,36 |
| **Total** | **280** | **100,0** | **514.576** | **100,0** | — |

Sierra tiene más días (168 frente a 112, base días), pero Costa vende más por día: $2.212,36 frente a $1.588,05, es decir, un 39,3 % más (base dólares). No coinciden porque el conteo de días depende del número de sucursales (3 contra 2), mientras que la venta media por día mide el desempeño de cada día de venta. Por eso el volumen total de Sierra ($266.792) supera al de Costa ($247.784) solo por acumulación de más días-sucursal.

## 4. Barras de volumen

<img src="figuras/barras_volumen_region.png" width="520" alt="Barras de volumen por región">

**Figura 3.** En base dólares, Sierra suma $266.792 (51,8 % del volumen) y Costa $247.784 (48,2 %): la ventaja de Sierra se reduce de 20 puntos en días a 3,7 puntos en dólares. Eje en «Ventas (USD)», separador de miles y escala desde cero.

<img src="figuras/barras_volumen_sucursal.png" width="520" alt="Barras de volumen por sucursal">

**Figura 4.** Ordenadas de mayor a menor, lidera Guayaquil Centro con $130.917, seguida de Guayaquil Norte ($116.867) y Quito Norte ($108.537); cierran Quito Sur ($85.784) y Cuenca ($72.471), pese a que todas tuvieron los mismos 56 días. Las barras horizontales ordenadas permiten leer los nombres y comparar magnitudes de un vistazo.

## 5. Pasteles

<img src="figuras/pastel_dias_region.png" width="460" alt="Pastel de días por región">

**Figura 5.** El pastel muestra la proporción de días: Sierra 60,0 % y Costa 40,0 %. Aporta poco frente a las barras de la Figura 1, porque es el mismo dato en otro formato y comparar 168 contra 112 es más preciso con alturas que con ángulos; solo sería preferible si el mensaje fuera exclusivamente «parte del todo».

<img src="figuras/pastel_volumen_sucursal.png" width="460" alt="Pastel de volumen por sucursal">

**Figura 6.** La participación por volumen es Guayaquil Centro 25,4 %, Guayaquil Norte 22,7 %, Quito Norte 21,1 %, Quito Sur 16,7 % y Cuenca 14,1 %. Con cinco porciones parecidas, el pastel no permite comparar bien: sin leer los porcentajes no se distingue con seguridad la porción mayor de la segunda, porque el ojo compara ángulos y áreas peor que longitudes. En su lugar usaría las barras horizontales ordenadas de la Figura 4.

## 6. Interpretación para gerencia

¿Qué estás contando: días o dólares? Sierra tiene más días (168 frente a 112) únicamente porque opera tres sucursales contra dos, pero Costa vende más por día ($2.212,36 frente a $1.588,05, +39,3 %). Gerencia no debería premiar la cobertura ni fijar metas por región sin ajustar por número de sucursales: conviene mirar la venta media por día, reforzar o revisar las sucursales de menor desempeño (Cuenca y Quito Sur) y estudiar qué hacen Guayaquil Centro y Guayaquil Norte para replicarlo.

## Checklist antes de entregar

- [x] Las tablas cierran en 280 y 1,0.
- [x] Los títulos dicen qué se muestra.
- [x] Los ejes tienen unidades.
- [x] Las barras arrancan en cero.
- [x] Las barras de sucursal están ordenadas y son horizontales.
- [x] El pastel de región tiene una frase de evaluación.
- [x] El pastel de sucursal tiene un diagnóstico.
- [x] Cada gráfico tiene 2–3 líneas de interpretación con cifras.
- [x] El código corre desde la raíz del repositorio.
- [x] Los gráficos están guardados en `figuras/`.

*Uso de IA: se usó Muse como apoyo para el código y la redacción; los resultados se verificaron ejecutando el script en Google Colab.*
