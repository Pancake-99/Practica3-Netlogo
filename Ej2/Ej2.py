# Análisis del modelo Nagel-Schreckenberg (resultados de BehaviorSpace)

# %% Celda 1: cargar datos
import pandas as pd
import matplotlib.pyplot as plt

# BehaviorSpace deja 6 líneas de información arriba de la tabla
df = pd.read_csv('experiment-table.csv', skiprows=6)

df['p_frenado'] = df['p_frenado'].round(2)
df['densidad'] = df['num_coches'] / 100      # 100 celdas en el anillo

# %% Celda 2: media y desviación por p_frenado y densidad (30 réplicas c/u)
resumen = df.groupby(['p_frenado', 'densidad']).agg(
    vel_media=('velocidad_promedio', 'mean'),
    vel_desv=('velocidad_promedio', 'std'),
    flujo_medio=('flujo_vehicular', 'mean'),
    flujo_desv=('flujo_vehicular', 'std'),
).reset_index()

pd.set_option('display.max_columns', None)
print(resumen.round(3))

# %% Celda 3: gráfica 1 (densidad vs velocidad promedio)
for p in [0.0, 0.3]:
    datos = resumen[resumen['p_frenado'] == p]
    plt.errorbar(datos['densidad'], datos['vel_media'], yerr=datos['vel_desv'],
                 fmt='o-', capsize=4, label='p_frenado = ' + str(p))
plt.xlabel('Densidad (coches / celda)')
plt.ylabel('Velocidad promedio (celdas / tick)')
plt.title('Diagrama fundamental: densidad vs velocidad')
plt.legend()
plt.grid(True)
plt.savefig('grafica_velocidad.png', dpi=150)
plt.show()

# %% Celda 4: gráfica 2 (densidad vs flujo vehicular)
for p in [0.0, 0.3]:
    datos = resumen[resumen['p_frenado'] == p]
    plt.errorbar(datos['densidad'], datos['flujo_medio'], yerr=datos['flujo_desv'],
                 fmt='o-', capsize=4, label='p_frenado = ' + str(p))
plt.xlabel('Densidad (coches / celda)')
plt.ylabel('Flujo vehicular promedio')
plt.title('Diagrama fundamental: densidad vs flujo')
plt.legend()
plt.grid(True)
plt.savefig('grafica_flujo.png', dpi=150)
plt.show()

# %% Celda 5: respuestas
# Pregunta 1: densidad donde el flujo es máximo, para cada p_frenado
for p in [0.0, 0.3]:
    datos = resumen[resumen['p_frenado'] == p]
    fila = datos.loc[datos['flujo_medio'].idxmax()]
    print('p_frenado =', p, '-> flujo máximo =', round(fila['flujo_medio'], 3),
          'en densidad =', fila['densidad'])

# Respuesta 1:
# - p_frenado = 0: flujo máximo 0.8 en densidad 0.2.
# - p_frenado = 0.3: flujo máximo 0.466 en densidad 0.1.
# Con p = 0 el tráfico es determinista: el flujo sube como densidad x vmax
# hasta la densidad crítica 1/(vmax+1) = 1/6 ≈ 0.167 y luego baja como
# 1 - densidad: sin espacio para ir a velocidad máxima, aparece congestión.
# Como la densidad se probó en pasos de 0.1, estos máximos son aproximados
# (el teórico con p = 0 sería 5/6 ≈ 0.83). Con p = 0.3 el máximo cae en el
# borde de la malla (0.1), así que el real podría estar por debajo de 0.1.

# Pregunta 2: capacidad máxima y variabilidad entre réplicas
for p in [0.0, 0.3]:
    datos = resumen[resumen['p_frenado'] == p]
    print('p_frenado =', p, '-> flujo máximo =', round(datos['flujo_medio'].max(), 3),
          '| desviación promedio del flujo entre réplicas =',
          round(datos['flujo_desv'].mean(), 3))

# Respuesta 2:
# - p_frenado = 0: capacidad 0.8, desviación promedio 0.0.
# - p_frenado = 0.3: capacidad 0.466 (≈ 42 % menos), desviación promedio 0.037.
# Con p = 0.3 algunos coches frenan al azar sin motivo; el frenado se propaga
# hacia atrás y forma atascos fantasma, así que baja la capacidad y el máximo
# se da a menor densidad. Cada réplica evoluciona distinto por el azar, y la
# desviación es mayor (hasta ≈ 0.06 para densidades 0.2-0.3). Con p = 0 el
# sistema es determinista: la desviación es nula.
