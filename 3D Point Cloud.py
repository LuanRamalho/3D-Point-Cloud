import matplotlib.pyplot as plt
from matplotlib.widgets import Button, Slider
import numpy as np

# Configuração da figura principal
fig = plt.figure(figsize=(9, 7))

# Espaço do gráfico 3D (deixando um espaço na parte inferior para os controles)
ax = fig.add_axes([0.1, 0.2, 0.8, 0.75], projection="3d")

# Quantidade inicial de pontos
initial_points = 5000


def generate_points(n):
    return np.random.randn(n, 3).astype(np.float32)


# Gerando os pontos iniciais
points = generate_points(initial_points)
scatter = ax.scatter(
    points[:, 0],
    points[:, 1],
    points[:, 2],
    s=2,
    alpha=0.6,
    c=points[:, 2],
    cmap="viridis",
)

ax.set_xlabel("Eixo X")
ax.set_ylabel("Eixo Y")
ax.set_zlabel("Eixo Z")
ax.set_title("Nuvem de Pontos 3D Interativa")

# --- Interface do Usuário (Widgets) ---

# Criando a barra deslizante (Slider) para escolher o número de pontos (100 a 20.000)
ax_slider = fig.add_axes([0.2, 0.08, 0.5, 0.03])
slider_points = Slider(
    ax=ax_slider,
    label="Qtd. Pontos ",
    valmin=100,
    valmax=20000,
    valinit=initial_points,
    valstep=100,
)

# Criando o botão para gerar novos pontos aleatórios
ax_button = fig.add_axes([0.75, 0.07, 0.15, 0.05])
button_reset = Button(ax_button, "Gerar Novos", color="lightgray", hovercolor="0.9")


# Função para atualizar o gráfico quando o slider ou o botão forem acionados
def update(val):
    num_points = int(slider_points.val)
    new_points = generate_points(num_points)

    # Limpa o gráfico anterior e redesenha com os novos pontos
    ax.clear()
    ax.scatter(
        new_points[:, 0],
        new_points[:, 1],
        new_points[:, 2],
        s=2,
        alpha=0.6,
        c=new_points[:, 2],
        cmap="viridis",
    )

    ax.set_xlabel("Eixo X")
    ax.set_ylabel("Eixo Y")
    ax.set_zlabel("Eixo Z")
    ax.set_title(f"Nuvem de Pontos 3D ({num_points} pontos)")
    fig.canvas.draw_idle()


# Conectando os eventos aos controles
slider_points.on_changed(update)
button_reset.on_clicked(update)

# Exibe a janela
plt.show()