# Atividade 1 - Resfriamento de um corpo

# Função dT/dt = -0,15 * (T - 25)
# Ponto inicial: T(0) = 100

# Intervalo = [0, 30]

# Função T[n + 1] = T[n] + h * [-0,15 * (T[n] - 25)]
# (com  h sendo o passo a cada ciclo)

import matplotlib.pyplot as plt
import math

# Passos usados nas aproximações
h = [1, 0.5, 0.1]

fimIntervalo = 30

temperaturas = [[100], [100], [100]]

for i in range(len(h)):
    # Vetores com os valores do ponto inicial
    tempo = [0]

    quantPontos = int(fimIntervalo / h[i])

    print(f"Aproximação com h = {h[i]} | Quantidade de pontos = {quantPontos}\n")

    for n in range(quantPontos):
        tempo.append(tempo[n] + h[i])

        novaTemp = temperaturas[i][n] + h[i] * (-0.15 * (temperaturas[i][n] - 25))

        temperaturas[i].append(novaTemp)

    if h[i] == 0.5:
        for n in range(len(temperaturas[i])):
            print(f"{tempo[n]:.1f} | {temperaturas[i][n]:.4f}\n")

    if h[i] == 1:
        plt.plot(tempo, temperaturas[i], label="h = 1", color="red")
    elif h[i] == 0.5:
        plt.plot(tempo, temperaturas[i], label="h = 0.5", color="green")
    elif h[i] == 0.1:
        plt.plot(tempo, temperaturas[i], label="h = 0.1", color="blue")

temperaturaExata = []

print("Cálculo da solução analítica de T(t):\n")

for n in range(len(tempo)):
    novaTemp = 25 + 75 * math.exp(-0.15 * tempo[n])

    temperaturaExata.append(novaTemp)

    # print(f"{tempo[n]:.1f} | {temperaturaExata[n]:.3f}\n")

plt.plot(tempo, temperaturaExata, label="Solução analítica", color="orange")

plt.title("Solução analítica e Aproximações com o Método de Euler")
plt.xlabel("Tempo (min)")
plt.ylabel("Temperatura (°C)")
plt.legend()

plt.show()
