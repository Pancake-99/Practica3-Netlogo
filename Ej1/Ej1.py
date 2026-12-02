# Análisis del modelo de Schelling (resultados de BehaviorSpace)

# %% Celda 1: cargar datos
import pandas as pd
import matplotlib.pyplot as plt

# BehaviorSpace deja 6 líneas de información arriba de la tabla
df = pd.read_csv('experiment-table.csv', skiprows=6)

# una corrida convergió si terminó con 100% de agentes felices
df['convergio'] = df['porcentaje_felices'] >= 100

# %% Celda 2: media y desviación por umbral (30 réplicas c/u)
resumen = df.groupby('umbral_similitud').agg(
    sim_media=('porcentaje_similitud_real', 'mean'),
    sim_desv=('porcentaje_similitud_real', 'std'),
    ticks_media=('ticks', 'mean'),
    ticks_desv=('ticks', 'std'),
    sin_converger=('convergio', lambda x: len(x) - x.sum()),
).reset_index()

pd.set_option('display.max_columns', None)
print(resumen.round(1))

# %% Celda 3: gráfica 1 (umbral vs similitud real)
plt.errorbar(resumen['umbral_similitud'], resumen['sim_media'],
             yerr=resumen['sim_desv'], fmt='o-', capsize=4, label='Similitud real')
plt.plot([0, 100], [0, 100], '--', color='gray', label='y = x')
plt.xlabel('umbral_similitud (%)')
plt.ylabel('% similitud real promedio')
plt.title('Umbral vs similitud real')
plt.legend()
plt.grid(True)
plt.savefig('grafica_similitud.png', dpi=150)
plt.show()

# %% Celda 4: gráfica 2 (umbral vs ticks)
plt.errorbar(resumen['umbral_similitud'], resumen['ticks_media'],
             yerr=resumen['ticks_desv'], fmt='o-', capsize=4, label='Ticks promedio')
plt.axhline(500, linestyle='--', color='red', label='Límite (500 ticks)')
plt.xlabel('umbral_similitud (%)')
plt.ylabel('Ticks promedio de convergencia')
plt.title('Umbral vs ticks de convergencia')
plt.legend()
plt.grid(True)
plt.savefig('grafica_ticks.png', dpi=150)
plt.show()

# %% Celda 5: respuestas
# Pregunta 1: similitud real con umbral 30%
sim30 = resumen[resumen['umbral_similitud'] == 30]['sim_media'].values[0]
print('Con umbral 30% la similitud real promedio es', round(sim30, 1), '%')

# Respuesta 1: con umbral 30% la similitud real promedio es ≈ 73.4 % (desv. ≈ 1.1),
# muy por encima del 30 % que cada agente exige. Cada agente solo pide un
# MÍNIMO, pero cuando un agente infeliz se muda llega a un barrio donde ya hay
# gente de su grupo y deja un barrio más homogéneo. Los agentes felices no se
# mueven, así que cada mudanza refuerza los grupos que ya existen
# (retroalimentación positiva). Se forman clústeres grandes: la segregación
# macro es mucho mayor que la preferencia micro.

# Pregunta 2: ¿desde qué umbral hay corridas que no convergen en 500 ticks?
print(resumen[resumen['sin_converger'] > 0][['umbral_similitud', 'ticks_media', 'sin_converger']])

# Respuesta 2: desde umbral = 80 %. Con 80 las 30 réplicas llegan a los 500
# ticks sin converger, mientras que con 70 las 30 convergen (≈ 45 ticks).
# - Hasta 70 los ticks crecen poco (≈ 2 con umbral 10, ≈ 30 con 60, ≈ 45 con 70)
#   y la similitud real sube hasta ≈ 99 %: el sistema se ordena en bloques
#   casi puros y todos quedan felices.
# - Con 80 un agente necesita casi todos sus vecinos iguales (≥ 7 de 8), así que
#   cualquier agente en un borde entre grupos queda infeliz. Siempre hay
#   infelices, que se mudan y desordenan a otros: el sistema nunca se estabiliza.
#   Por eso la similitud real baja a ≈ 61 % (en lugar de seguir subiendo) y los
#   ticks se quedan en el límite de 500.
# Como solo se probaron pasos de 10, el umbral exacto está entre 70 y 80.
