import random
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

# Função para calcular a aproximação de pi (calculando o valor de um quadrante e então multiplicando por 4)
def aproximar_pi_calculo(num_pontos):
    dentro_circulo = sum(random.uniform(0, 1)**2 + random.uniform(0, 1)**2 <= 1 for _ in range(num_pontos))
    return 4 * dentro_circulo / num_pontos

# Gerando gráfico para visualizar melhor a ideia
def visualizar_aproximacao(num_pontos_plot):
    dentro_x, dentro_y = [], []
    fora_x, fora_y = [], []

    # Gerando pontos para o gráfico
    for _ in range(num_pontos_plot):
        x, y = random.uniform(0, 1), random.uniform(0, 1)
        if x**2 + y**2 <= 1:
            dentro_x.append(x)
            dentro_y.append(y)
        else:
            fora_x.append(x)
            fora_y.append(y)

    # calculando pi com os pontos do gráfico para exibir no título
    pi_grafico = 4 * len(dentro_x) / num_pontos_plot
    
    fig, ax = plt.subplots(figsize=(6,6))
    ax.scatter(dentro_x, dentro_y, color='blue', s=1, label='Dentro do círculo')
    ax.scatter(fora_x, fora_y, color='red', s=1, label='Fora do círculo')
    circ = Arc((0, 0), 2, 2, theta1=0, theta2=90, color='green', linewidth=2)
    ax.add_patch(circ)
    ax.set_aspect('equal')
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.legend()
    plt.title(f'Aproximação de π (Monte Carlo)\nπ ≈ {pi_grafico:.5f} com {num_pontos_plot} pontos')
    plt.show()

# --- Exemplo de Uso ---
# 1. Calcular com alta precisão (sem plotar)
pi_alta_precisao = aproximar_pi_calculo(2_000_000)
print(f"Aproximação de alta precisão (2M pontos): {pi_alta_precisao}")

# 2. Visualizar a ideia com menos pontos
visualizar_aproximacao(5000)