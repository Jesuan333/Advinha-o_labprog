import customtkinter as ctk
import random


# ===============================
# Variáveis do jogo
# ===============================

numero_secreto = random.randint(1, 100)
nome_jogador = ""
tentativas = 0

# Estatísticas de todos os jogadores
estatisticas = {}


# ===============================
# Limpa a tela atual
# ===============================

def limpar_tela():
    for item in tela.winfo_children():
        item.destroy()


# ===============================
# Reinicia a partida
# ===============================

def reiniciar_jogo():
    global numero_secreto, tentativas

    numero_secreto = random.randint(1, 100)
    tentativas = 0

    tela_chute()


# ===============================
# Tela de estatísticas
# ===============================

def tela_estatisticas():
    limpar_tela()

    if nome_jogador == "":
        texto = ctk.CTkLabel(
            tela,
            text="Nenhum jogador cadastrado ainda.",
            font=("Arial", 24, "bold"),
            text_color="#ffffff"
        )
        texto.pack(pady=30)

    else:
        dados = estatisticas[nome_jogador]

        if dados["rodadas"] > 0:
            media = dados["tentativas"] / dados["rodadas"]
        else:
            media = 0

        texto = ctk.CTkLabel(
            tela,
            text=f""" Estatística de jogo de {nome_jogador}\n\nNome: {nome_jogador}\nRodadas: {dados["rodadas"]}\nTentativas totais: {dados["tentativas"]}\nMédia de tentativas por vitória: {media:.1f} """,
        font=("Arial", 24, "bold"),
        text_color="#ffffff"
        )

        texto.pack(pady=30)
        
    botao_novo = ctk.CTkButton(
        tela,
        text="Jogar novamente",
        command=reiniciar_jogo, width=200,
        height=50,
        corner_radius=20,        # bordas arredondadas
        fg_color="#28850B",      # cor de fundo
        hover_color="#00fd37",   # cor ao passar o mouse
        text_color="white",
        font=("Arial", 16, "bold"),
        border_width=2,
        border_color="white"
    )

    botao_novo.pack(pady=10)
    
    voltar = ctk.CTkButton(
        tela,
        text="Voltar ao menu",
        command=menu, width=200,
        height=50,
        corner_radius=20,        # bordas arredondadas
        fg_color="#1513A3",      # cor de fundo
        hover_color="#0e09fa",   # cor ao passar o mouse
        text_color="white",
        font=("Arial", 16, "bold"),
        border_width=2,
        border_color="white"
    )

    voltar.pack(pady=10)
    



# ===============================
# Menu inicial
# ===============================

def menu():
    limpar_tela()

    titulo = ctk.CTkLabel(
        tela,
        text="JOGO DE ADIVINHAÇÃO",
        font=("Arial", 24, "bold"),
        text_color="#ffffff"
    )
    titulo.pack(pady=30)

    botao_jogar = ctk.CTkButton(
        tela,
        text="Começar jogo",
        command=tela_nome, width=200,
        height=50,
        corner_radius=20,        # bordas arredondadas
        fg_color="#1f538d",      # cor de fundo
        hover_color="#14375e",   # cor ao passar o mouse
        text_color="white",
        font=("Arial", 16, "bold"),
        border_width=2,
        border_color="white"
    )
    botao_jogar.pack(pady=10)

    botao_sair = ctk.CTkButton(
        tela,
        text="Sair",
        command=janela.destroy, width=200,
        height=50,
        corner_radius=20,        # bordas arredondadas
        fg_color="#e03b3b",      # cor de fundo
        hover_color="#ff0c0c",   # cor ao passar o mouse
        text_color="white",
        font=("Arial", 16, "bold"),
        border_width=2,
        border_color="white"
    )
    botao_sair.pack(pady=10)


# ===============================
# Tela de nome
# ===============================

def tela_nome():
    limpar_tela()

    texto = ctk.CTkLabel(
        tela,
        text="Digite seu nome ou apelido:",
        font=("Arial", 24, "bold"),
        text_color="#ffffff"
    )
    texto.pack(pady=20)

    entrada_nome = ctk.CTkEntry(
        tela,
        placeholder_text="Nome do jogador", width=200,
        height=40,
        corner_radius=10,
        fg_color="#666666",
        text_color="white",
        border_width=1,
        border_color="gray"
    )
    entrada_nome.pack(pady=10)


    def salvar_nome():
        global nome_jogador

        nome_jogador = entrada_nome.get()

        if nome_jogador not in estatisticas:
            estatisticas[nome_jogador] = {
                "vitorias": 0,
                "rodadas": 0,
                "tentativas": 0
            }

        tela_chute()


    botao = ctk.CTkButton(
        tela,
        text="Continuar",
        command=salvar_nome, width=200,
        height=50,
        corner_radius=20,        # bordas arredondadas
        fg_color="#1f538d",      # cor de fundo
        hover_color="#14375e",   # cor ao passar o mouse
        text_color="white",
        font=("Arial", 16, "bold"),
        border_width=2,
        border_color="white"
    )

    botao.pack(pady=20)


# ===============================
# Tela dos chutes
# ===============================

def tela_chute():
    limpar_tela()

    titulo = ctk.CTkLabel(
        tela,
        text=f"{nome_jogador}, descubra o número de 1 a 100\nInsira apenas números inteiros!",
        font=("Arial", 24, "bold"),
        text_color="#ffffff"
    )

    titulo.pack(pady=20)

    entrada_chute = ctk.CTkEntry(
        tela,
        placeholder_text="Digite seu chute",
        width=200,
        height=40,
        corner_radius=10,
        fg_color="#666666",
        text_color="white",
        border_width=1,
        border_color="gray"
    )

    entrada_chute.pack(pady=10)

    resposta = ctk.CTkLabel(
        tela,
        text=""
    )

    resposta.pack(pady=10)


    def verificar():
        global tentativas

        chute = int(entrada_chute.get())

        if chute < 1 or chute > 100:
            resposta.configure(
            text="ERRO: Digite um número entre 1 e 100!",
            text_color="red",
            font=("Arial", 16, "bold")
        )
            return


        tentativas += 1
        estatisticas[nome_jogador]["tentativas"] += 1


        if chute > numero_secreto:
            resposta.configure(
                text=f"O número secreto é menor que {chute}!",
                text_color="#fffb00",
                font=("Arial", 16, "bold")
            )

        elif chute < numero_secreto:
            resposta.configure(
                text=f"O número secreto é maior que {chute}!",
                text_color="#fffb00",
                font=("Arial", 16, "bold")
            )

        else:
            estatisticas[nome_jogador]["rodadas"] += 1

            resposta.configure(
                text="Parabéns! Você acertou!",
                text_color="#00ff00",
                font=("Arial", 16, "bold")
            )

            tela_vitoria()

    botao = ctk.CTkButton(
        tela,
        text="Enviar chute",
        command=verificar, width=200,
        height=50,
        corner_radius=20,        # bordas arredondadas
        fg_color="#0b911d",      # cor de fundo
        hover_color="#0aca4a",   # cor ao passar o mouse
        text_color="white",
        font=("Arial", 16, "bold"),
        border_width=2,
        border_color="white"
    )

    botao.pack(pady=20)


# ===============================
# Tela de vitória
# ===============================

def tela_vitoria():
    limpar_tela()

    mensagem = ctk.CTkLabel(
        tela,
        text=f"""Parabéns, {nome_jogador}!!\nVocê acertou em  {tentativas}  tentativas!""",
        font=("Arial", 24, "bold"),
        text_color="#ffffff", 
        justify="center"
    )

    mensagem.pack(pady=20)


    botao_novo = ctk.CTkButton(
        tela,
        text="Jogar novamente",
        command=reiniciar_jogo, width=200,
        height=50,
        corner_radius=20,        # bordas arredondadas
        fg_color="#1f538d",      # cor de fundo
        hover_color="#14375e",   # cor ao passar o mouse
        text_color="white",
        font=("Arial", 16, "bold"),
        border_width=2,
        border_color="white"
    )

    botao_novo.pack(pady=10)

    botao_estatisticas = ctk.CTkButton(
        tela,
        text="Estatísticas do jogador",
        command=tela_estatisticas, 
        width=200,
        height=50,
        corner_radius=20,        # bordas arredondadas
        fg_color="#b9b714",      # cor de fundo
        hover_color="#ecf012",   # cor ao passar o mouse
        text_color="white",
        font=("Arial", 16, "bold"),
        border_width=2,
        border_color="white"
    )
    botao_estatisticas.pack(pady=10)





# ===============================
# Janela principal
# ===============================


janela = ctk.CTk()

janela.title("Jogo de Adivinhação")
janela.geometry("700x450")


tela = ctk.CTkFrame(janela)

tela.pack(
    expand=True,
    fill="both"
)

# UI e UX
ctk.set_appearance_mode("Dark")


# Inicia o programa
menu()

janela.mainloop()