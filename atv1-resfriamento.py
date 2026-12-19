# --------------------------------------
# Atividade 1 - Resfriamento de um corpo
# --------------------------------------

# Função dT/dt = -0,15 * (T - 25)
# Ponto inicial: T(0) = 100

# Intervalo = [0, 30]

# Função T[n + 1] = T[n] + h * [-0,15 * (T[n] - 25)]
# (com  h sendo o passo a cada ciclo)

import matplotlib.pyplot as plt
import math

# --------------------------------------
# Inicializando os parâmetros e valores
# --------------------------------------

# Passos usados nas aproximações
h = [1, 0.5, 0.1]

fimIntervalo = 30

# Vetores com os valores do ponto inicial
tempo = [[0], [0], [0]]
temperaturas = [[100], [100], [100]]

# --------------------------------------
# Cálculo de cada Solução Numérica
# --------------------------------------

for i in range(len(h)):
    quantPontos = int(fimIntervalo / h[i])

    print(f"Aproximação com h = {h[i]} | Quantidade de pontos = {quantPontos}\n")

    for n in range(quantPontos):
        tempo[i].append(tempo[i][n] + h[i])

        novaTemp = temperaturas[i][n] + h[i] * (-0.15 * (temperaturas[i][n] - 25))

        temperaturas[i].append(novaTemp)

        if h[i] == 1:
            print(f"{tempo[i][n + 1]:.1f} | {temperaturas[i][n + 1]:.4f}\n")

    if h[i] == 1:
        plt.plot(tempo[i], temperaturas[i], label="h = 1", color="red")
    elif h[i] == 0.5:
        plt.plot(tempo[i], temperaturas[i], label="h = 0.5", color="green")
    elif h[i] == 0.1:
        plt.plot(tempo[i], temperaturas[i], label="h = 0.1", color="blue")

    print("--------------------------------------\n")

# --------------------------------------
# Cálculo da Solução Analítica
# --------------------------------------

temperaturaExata = []

print("Cálculo da solução analítica de T(t):\n")

for n in range(len(tempo[2])):
    novaTemp = 25 + 75 * math.exp(-0.15 * tempo[2][n])

    temperaturaExata.append(novaTemp)

    print(f"{tempo[2][n]:.1f} | {temperaturaExata[n]:.3f}\n")

plt.plot(tempo[2], temperaturaExata, label="Solução analítica", color="orange")

# --------------------------------------
# Cálculo do Erro Absoluto Máximo de cada solução numérica
# --------------------------------------

erros = [[], [], []]

for i in range(len(h)):
    indiceProporcional = int(h[i] / h[2])

    for n in range(1, len(tempo[i])):
        erroAbsoluto = abs(temperaturaExata[n * indiceProporcional] - temperaturas[i][n])

        erros[i].append(erroAbsoluto)

        # if h[i] == 0.1:
            # print(f"Erro absoluto ({temperaturaExata[n * indiceProporcional]:.4f} - {temperaturas[i][n]:.4f}) = {erroAbsoluto}\n")

    erroMaximo = max(erros[i])
    print(f"Erro máximo para a solução (h = {h[i]}) = {erroMaximo}\n")

# --------------------------------------
# Estimativa de t quando T(t) = 30
# --------------------------------------

tempAlvo = 30

# Verificando quais são os dois pontos cuja temperatura mais se aproxima de 30
for n in range(len(temperaturaExata)):
    if temperaturaExata[n] < 30:  
        tempo1 = tempo[2][n - 1]
        temperatura1 = temperaturaExata[n - 1]
        tempo2 = tempo[2][n]
        temperatura2 = temperaturaExata[n]

        print(f"tempo1 = {tempo1:.3f}; y1 = {temperatura1:.4f}; tempo2 = {tempo2:.3f}; temperatura2 = {temperatura2:.4f}")

        # Usando interpolação linear para encontrar o valor de t quando y = 30
        interpolacaoLinear = tempo1 + ((tempAlvo - temperatura1) / (temperatura2 - temperatura1)) * (tempo2 - tempo1)

        print(f"Valor de t quando a temperatura atinge 30°C -> t = {interpolacaoLinear} min")

        break

# --------------------------------------
# Plotagem do gráfico
# --------------------------------------

plt.title("Solução analítica e Aproximações com o Método de Euler")
plt.xlabel("Tempo (min)")
plt.ylabel("Temperatura (°C)")
plt.grid()
plt.legend()

plt.show()