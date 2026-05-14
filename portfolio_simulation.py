import numpy as np
import matplotlib.pyplot as plt

# Parámetros
capital_inicial = 10000
años = 10
simulaciones = 5000

# Pesos de la cartera
pesos = np.array([0.5, 0.3, 0.2])

# Rentabilidades medias anuales
medias = np.array([0.08, 0.11, 0.03])

# Matriz de covarianzas
cov = np.array([
    [0.0225, 0.018, 0.002],
    [0.018, 0.04, 0.001],
    [0.002, 0.001, 0.005]
])

resultados = []

for sim in range(simulaciones):

    capital = capital_inicial

    for año in range(años):

        # Generar retornos aleatorios correlacionados
        retornos = np.random.multivariate_normal(medias, cov)

        # Retorno de la cartera
        retorno_cartera = np.dot(pesos, retornos)

        capital *= (1 + retorno_cartera)

    resultados.append(capital)

# Resultados
print("Valor esperado:", round(np.mean(resultados), 2))
print("Mediana:", round(np.median(resultados), 2))
print("Percentil 5%:", round(np.percentile(resultados, 5), 2))
print("Percentil 95%:", round(np.percentile(resultados, 95), 2))

# Gráfico
plt.hist(resultados, bins=60)
plt.xlabel("Valor final cartera")
plt.ylabel("Frecuencia")
plt.title("Monte Carlo Portfolio Simulation")
plt.show()
