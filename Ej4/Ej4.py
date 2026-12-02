# Análisis del modelo de hormigas y feromonas (resultados de BehaviorSpace)

# %% Celda 1: cargar datos
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# BehaviorSpace deja 6 líneas de información arriba de la tabla
df = pd.read_csv('experiment-table.csv', skiprows=6)

# %% Celda 2: media y desviación por tasa de evaporación (30 réplicas c/u)
resumen = df.groupby('tasa_evaporacion').agg(
    comida_media=('comida_recolectada', 'mean'),
    comida_desv=('comida_recolectada', 'std'),
    pctA_media=('porcentaje_viajes_A', 'mean'),
    pctA_desv=('porcentaje_viajes_A', 'std'),
    pctB_media=('porcentaje_viajes_B', 'mean'),
    pctB_desv=('porcentaje_viajes_B', 'std'),
).reset_index()

pd.set_option('display.max_columns', None)
print(resumen.round(2))

# %% Celda 3: gráfica 1 (evaporación vs comida recolectada)
plt.errorbar(resumen['tasa_evaporacion'], resumen['comida_media'],
             yerr=resumen['comida_desv'], fmt='o-', capsize=4)
plt.xlabel('tasa_evaporacion')
plt.ylabel('Comida recolectada promedio (1000 ticks)')
plt.title('Evaporación vs comida recolectada')
plt.grid(True)
plt.savefig('grafica_comida.png', dpi=150)
plt.show()

# %% Celda 4: gráfica 2 (% de viajes a la fuente A vs B)
x = np.arange(len(resumen))
plt.bar(x - 0.2, resumen['pctA_media'], width=0.4, label='Fuente A (cercana)')
plt.bar(x + 0.2, resumen['pctB_media'], width=0.4, label='Fuente B (lejana)')
plt.xticks(x, resumen['tasa_evaporacion'])
plt.xlabel('tasa_evaporacion')
plt.ylabel('% de viajes')
plt.title('Explotación de cada fuente según la evaporación')
plt.legend()
plt.grid(True, axis='y')
plt.savefig('grafica_fuentes.png', dpi=150)
plt.show()

# %% Celda 5: respuestas
# Pregunta 1: tasa de evaporación que maximiza la comida recolectada
mejor = resumen.loc[resumen['comida_media'].idxmax()]
print('Mejor tasa_evaporacion =', mejor['tasa_evaporacion'],
      '-> comida promedio =', round(mejor['comida_media'], 1))

# Respuesta 1: la mejor tasa es 0.05 (≈ 943 de comida, desv. ≈ 54).
# - Muy baja (0.01 -> ≈ 749): la feromona casi no desaparece y se acumula
#   hasta el tope de 100; el gradiente deja de ser informativo y los rastros
#   viejos siguen atrayendo hormigas.
# - Muy alta (0.50 -> ≈ 309): el rastro desaparece antes de que otra hormiga
#   lo encuentre (A está a ~15 pasos del nido) y casi no hay refuerzo.
# - Intermedia: los rastros buenos se refuerzan y los malos se borran.

# Pregunta 2: ¿se prioriza la fuente A?
for _, fila in resumen.iterrows():
    print('tasa', fila['tasa_evaporacion'], '-> % viajes a A =',
          round(fila['pctA_media'], 1), '| % viajes a B =',
          round(fila['pctB_media'], 1))

# Respuesta 2: sí, A recibe entre 59 % (tasa 0.05) y 74 % (tasa 0.2) de los
# viajes, más que B en todas las tasas. Ninguna hormiga conoce coordenadas: es
# estigmergia (comunicación indirecta por el entorno).
# 1) Un viaje a A es más corto: cada hormiga completa más viajes y deja más
#    feromona por tick en esa ruta.
# 2) En la ruta a B la feromona se evapora más durante el trayecto.
# 3) Las hormigas siguen el rastro más fuerte, lo que lo refuerza más
#    (retroalimentación positiva), sin control central ni memoria espacial.
