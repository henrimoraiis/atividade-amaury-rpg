# ==========================================
# SIMULADOR DE COMBATE RPG
# ==========================================
# Lista com os nomes dos monstros
monstros = ["Goblin", "Orc", "Esqueleto", "Dragão"]
# Vida inicial do herói
vida_heroi = 100
print("===== INÍCIO DA AVENTURA =====")
# FOR:
# percorre a lista de monstros
for monstro in monstros:
    print(f"\nUm {monstro} apareceu!")
    # Cada monstro começa com 30 de vida
    vida_monstro = 30
    # WHILE:
    # continua o combate enquanto
    # o monstro tiver vida maior que 0
    while vida_monstro > 0:
        print("\n--- TURNO DE COMBATE ---")
        print(f"Vida do Herói: {vida_heroi}")
        print(f"Vida do {monstro}: {vida_monstro}")
        # Dano causado pelo herói
        dano_heroi = int(input("Digite o dano causado ao monstro: "))
        # Atualiza vida do monstro
        vida_monstro -= dano_heroi
        # Verifica se o monstro foi derrotado
        if vida_monstro <= 0:
            print(f"\nO {monstro} foi derrotado!")
            break
        # Dano causado pelo monstro
        dano_monstro = 5
        # Atualiza vida do herói
        vida_heroi -= dano_monstro
        print(f"O {monstro} atacou e causou {dano_monstro} de dano!")
        # Verifica se o herói morreu
        if vida_heroi <= 0:
            print("\nO herói foi derrotado!")
            break
    # Se o herói morrer, encerra o jogo
    if vida_heroi <= 0:
        break
# Resultado final
if vida_heroi > 0:
    print("\n===== TODOS OS MONSTROS FORAM DERROTADOS =====")
    print(f"Vida final do herói: {vida_heroi}")
else:
    print("\n===== GAME OVER =====")

