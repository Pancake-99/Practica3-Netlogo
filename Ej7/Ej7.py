# Análisis del modelo Boids (resultados de BehaviorSpace)

# %% Celda 1: cargar datos
import pandas as pd
import matplotlib.pyplot as plt

# BehaviorSpace deja 6 líneas de información arriba de la tabla
df = pd.read_csv('experiment-table.csv', skiprows=6)

# %% Celda 2: media y desviación por peso_alineacion (30 réplicas c/u)
resumen = df.groupby('peso_alineacion').agg(
    pol_media=('polarizacion', 'mean'),
    pol_desv=('polarizacion', 'std'),
    vec_media=('vecinos_promedio', 'mean'),
    vec_desv=('vecinos_promedio', 'std'),
).reset_index()

pd.set_option('display.max_columns', None)
print(resumen.round(3))

# %% Celda 3: gráfica 1 (peso_alineacion vs polarización)
plt.errorbar(resumen['peso_alineacion'], resumen['pol_media'],
             yerr=resumen['pol_desv'], fmt='o-', capsize=4, label='Polarización')
plt.axhline(0.85, linestyle='--', color='red', label='Umbral 0.85')
plt.xlabel('peso_alineacion')
plt.ylabel('Polarización promedio (500 ticks)')
plt.title('Transición orden-desorden')
plt.legend()
plt.grid(True)
plt.savefig('grafica_polarizacion.png', dpi=150)
plt.show()

# %% Celda 4: gráfica 2 (peso_alineacion vs vecinos promedio)
plt.errorbar(resumen['peso_alineacion'], resumen['vec_media'],
             yerr=resumen['vec_desv'], fmt='o-', capsize=4, color='green')
plt.xlabel('peso_alineacion')
plt.ylabel('Vecinos promedio (radio_vision = 5)')
plt.title('Agrupamiento según el peso de alineación')
plt.grid(True)
plt.savefig('grafica_vecinos.png', dpi=150)
plt.show()

# %% Celda 5: respuestas
# Pregunta 1: primer peso_alineacion con polarización promedio > 0.85
sobre_umbral = resumen[resumen['pol_media'] > 0.85]
if len(sobre_umbral) > 0:
    print('Primer peso_alineacion con polarizacion > 0.85:',
          sobre_umbral['peso_alineacion'].min())
else:
    print('Ningún peso_alineacion supera 0.85 de polarización.')

# Respuesta 1: el primer valor es peso_alineacion = 1.0 (polarización ≈ 0.90).
# Con peso bajo, separación y cohesión dominan y cada agente va a su rumbo
# (0.0 -> ≈ 0.08). La polarización crece rápido entre 0.3 (≈ 0.48) y 1.0
# (transición de fase; en 0.6 ≈ 0.81 aún no llega al umbral) y satura cerca
# de 1 (2.5 -> ≈ 0.98): una bandada sincronizada. Como solo se probaron 6
# pesos, el umbral exacto está en algún punto entre 0.6 y 1.0.

# Pregunta 2: caso peso_alineacion = 0.0
fila0 = resumen[resumen['peso_alineacion'] == 0.0]
print('Con peso_alineacion = 0.0: polarizacion =', round(fila0['pol_media'].values[0], 3),
      '| vecinos_promedio =', round(fila0['vec_media'].values[0], 2))

# Respuesta 2: polarización ≈ 0.08 y vecinos promedio ≈ 4.27 (una corrida: 0.121
# y 4.64). Sin alineación nadie copia el rumbo: los agentes quedan dispersos,
# con grupos pequeños y cambiantes, cada uno en una dirección distinta, y los
# rumbos se cancelan en el vector promedio (polarización ≈ 0). Hay algo de
# agrupamiento por la cohesión: 100 agentes repartidos al azar tendrían ≈ 3
# vecinos en radio 5 y se observan ≈ 4.3. Pero es mucho menos que con
# alineación (≈ 25 con peso 1.0 y ≈ 31 con 2.5), donde forman una sola
# bandada. Es decir: ligeramente agrupados, pero desordenados.
