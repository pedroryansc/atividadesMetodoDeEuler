# --------------------------------------------
# Atividade 2 - Sistema massa-mola-amortecedor
# --------------------------------------------

# Pontos iniciais: x(0) = 1 m; x'(0) = 0 m/s

# Funções de 1ª ordem:
# dx1/dt = x2
# dx2/dt = - 2,5 * x1 - 0,4 * x2

# Intervalo = [0, 20]

import matplotlib.pyplot as plt

# Passos usados nas soluções
h = [0.5, 0.1, 0.01]

fimIntervalo = 6

# Vetores com os valores do ponto inicial
tempo = [[0], [0], [0]]
posicao = [[1], [1], [1]]
velocidade = [[0], [0], [0]]

# Preparação da plotagem dos gráficos
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

# --------------------------------------
# Cálculo de cada Solução Numérica
# --------------------------------------

for i in range(len(h)):
    quantPontos = int(fimIntervalo / h[i])

    print(f"Aproximação de x (Posição) e x' (ou v = Velocidade) com h = {h[i]} | Quantidade de pontos = {quantPontos}\n")

    for n in range(quantPontos):
        tempo[i].append(tempo[i][n] + h[i])

        novaPosicao = posicao[i][n] + h[i] * velocidade[i][n]
        posicao[i].append(novaPosicao)

        novaVelocidade = velocidade[i][n] + h[i] * (- 2.5 * posicao[i][n] - 0.4 * velocidade[i][n])
        velocidade[i].append(novaVelocidade)

        if h[i] == 0.5:
            print(f"{tempo[i][n + 1]:.2f} | Posição = {posicao[i][n + 1]:.4f} | Velocidade = {velocidade[i][n + 1]:.4f}\n")

    ax1.plot(tempo[i], posicao[i], label=f"h = {h[i]}")
    ax2.plot(tempo[i], velocidade[i], label=f"h = {h[i]}")

# --------------------------------------
# Plotagem dos gráficos das soluções numéricas
# --------------------------------------

ax1.set_title("Aproximação de x com o método de Euler")
ax1.set_xlabel("Tempo (s)")
ax1.set_ylabel("Posição (m)")
ax1.grid(True)
ax1.legend()

ax2.set_title("Aproximação de v (x') com o método de Euler")
ax2.set_xlabel("Tempo (s)")
ax2.set_ylabel("Velocidade (m/s)")
ax2.grid(True)
ax2.legend()

plt.show()

# --------------------------------------
# Retrato da fase do sistema (x vs. v -- Posição vs. Velocidade)
# --------------------------------------

for i in range(len(h)):
    plt.plot(posicao[i], velocidade[i], label=f"h = {h[i]}")

plt.title("Retrato de fase do sistema (Posição vs. Velocidade)")
plt.xlabel("Posição (m)")
plt.ylabel("Velocidade (m/s)")
plt.grid(True)
plt.legend()

plt.show()

# --------------------------------------
# Cálculo da Energia Mecânica do sistema e gráfico
# --------------------------------------

# Função da energia mecânica do sistema
# E(t) = v(t)² + 2,5 * x(t)²

# Ponto inicial: E(0) = 2,5

energia = [[2.5], [2.5], [2.5]]

for i in range(len(h)):
    for n in range(len(tempo[i]) - 1):
        valor = energia[i][n] + h[i] * ((velocidade[i][n] ** 2) + 2.5 * (posicao[i][n]))

        energia[i].append(valor)

    plt.plot(tempo[i], energia[i], label=f"h = {h[i]}")

plt.title("Solução numérica de E(t) com método de Euler")
plt.xlabel("Tempo")
plt.ylabel("Energia (J)")
plt.legend()
plt.grid(True)

plt.show()