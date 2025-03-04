#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
from campo_minado import Tabuleiro
import random
from typing import Any

def tabuleiro_inicial(tamanho):
    """
    Cria um novo tabuleiro com minas em posições aleatórias.

    Args:
        tamanho (int): Tamanho do lado do tabuleiro.

    Returns:
        Tabuleiro: Objeto de tabuleiro inicializado com minas posicionadas aleatoriamente.
    """
    tabuleiro = [[0 for _ in range(tamanho)] for _ in range(tamanho)]
    posicao_minas = random.sample(range(tamanho * tamanho), tamanho)
    for pos in posicao_minas:
        linha = pos // tamanho
        coluna = pos % tamanho
        tabuleiro[linha][coluna] = "B"
    return Tabuleiro(tabuleiro)


class Jogo:
    """
    Classe que representa o jogo Campo Minado.
    """

    max_dicas = None
    max_bombas = None

    def __init__(self):
        """
        Inicializa a instância do jogo.
        """
        self.tabuleiro = None
        self.dificuldade = None
        self.jogo_terminado = False
        self.dicas_disponiveis = self.max_dicas
        self.bombas_disponiveis = self.max_bombas

    def iniciar_jogo(self, dificuldade):
        """
        Inicia um novo jogo com a dificuldade especificada.

        Args:
            dificuldade (int): Tamanho do campo e quantidade de minas.
        """
        self.dificuldade = dificuldade
        self.tabuleiro = tabuleiro_inicial(self.dificuldade)
        self.jogo_terminado = False

    def revelar_celula(self, linha, coluna):
        """
        Revela a célula na posição especificada.

        Args:
            linha (int): Índice da linha.
            coluna (int): Índice da coluna.
        """
        if self.tabuleiro.campo_3[linha][coluna] == "-":
            self.tabuleiro.verifica_matriz(linha, coluna)
            if self.tabuleiro.campo_2[linha][coluna] == "B":
                self.jogo_terminado = True
            elif self.tabuleiro.verifica_mina():
                self.jogo_terminado = True
            elif self.verificar_vitoria():
                self.jogo_terminado = True

    def verificar_vitoria(self):
        """
        Verifica se o jogador venceu o jogo.

        Returns:
            bool: True se o jogador venceu, False caso contrário.
        """
        for i in range(len(self.tabuleiro.campo_3)):
            for j in range(len(self.tabuleiro.campo_3[i])):
                if self.tabuleiro.campo_3[i][j] == '-' and self.tabuleiro.campo_2[i][j] != 'B':
                    return False
        return True

    def obter_dica(self, tabuleiro):
        """
        Obtém uma dica para o jogador, revelando uma célula segura.

        Args:
            tabuleiro (Tabuleiro): Tabuleiro atual do jogo.

        Returns:
            tuple: Coordenadas da célula segura para revelar.
        """
        linha, coluna = self.encontrar_celula_segura(tabuleiro)
        return linha, coluna

    def encontrar_celula_segura(self, tabuleiro):
        """
        Encontra uma célula segura para o jogador revelar.

        Args:
            tabuleiro (Tabuleiro): Tabuleiro atual do jogo.

        Returns:
            tuple: Coordenadas da célula segura para revelar.
        """
        for i in range(len(tabuleiro.campo_3)):
            for j in range(len(tabuleiro.campo_3[i])):
                if tabuleiro.campo_2[i][j] != "B" and tabuleiro.campo_3[i][j] == "-":
                    return i, j
        return None, None


class InterfaceGrafica(tk.Tk):
    """
    Classe que representa a interface gráfica do jogo Campo Minado.
    """

    def __init__(self):
        """
        Inicializa a instância da interface gráfica.
        """
        super().__init__()
        self.title("Campo Minado")
        self.jogo = Jogo()
        self.campo_frame = tk.Frame(self)
        self.campo_frame.pack(padx=10, pady=10)
        self.frame_dificuldade = tk.Frame(self)
        self.frame_dificuldade.pack(padx=10, pady=10)
        self.frame_botoes = tk.Frame(self)
        self.frame_botoes.pack(padx=10, pady=10)
        self.botoes = []
        self.max_dicas = None
        self.max_bombas = None
        self.cor_campo = "lightgray"
        self.cor_botao = "white"
        self.cor_numero = "black"
        try:
            imagem_bomba = Image.open("mina.png").resize((30, 30))
            self.imagem_bomba_tk = ImageTk.PhotoImage(imagem_bomba)
        except Exception as e:
            messagebox.showerror("Erro de Imagem", f"Erro ao carregar a imagem 'mina.png': {e}")
            self.imagem_bomba_tk = None  # Define como None se a imagem não puder ser carregada
        self.style = ttk.Style()
        self.style.configure("TButton", font=("Arial", 12), padding=12, width=10)

        self.criar_widgets()

    def criar_widgets(self):
        """
        Cria e organiza os widgets na interface gráfica.
        """
        # Rótulo de dificuldade
        self.dificuldade_label = tk.Label(
            self.frame_dificuldade, text="Digite a dificuldade (tamanho do campo e quantidade de minas):",
            font=("Arial", 12))
        self.dificuldade_label.pack(side="left")
        self.dificuldade_entry = tk.Entry(self.frame_dificuldade, font=("Arial", 12))
        self.dificuldade_entry.pack(side="left")

        # Botão de iniciar jogo
        self.iniciar_button = ttk.Button(
            self.frame_dificuldade, text="Iniciar Jogo", command=self.iniciar_jogo, style="TButton")
        self.iniciar_button.pack(side="left", padx=10)

        # Botão de reiniciar jogo
        self.reset_button = ttk.Button(
            self.frame_botoes, text="Reset", command=self.reiniciar_jogo, style="TButton")
        self.reset_button.pack(side="left", padx=10)
        self.reset_button.config(state="disabled")

        # Botão para solicitar dicas
        self.dica_button = ttk.Button(
            self.frame_botoes, text="Dica", command=self.solicitar_dica, style="TButton")
        self.dica_button.pack(side="left", padx=10)

        # Botão para sair do jogo
        sair_button = ttk.Button(
            self.frame_botoes, text="Sair", command=self.sair_jogo, style="TButton")
        sair_button.pack(side="left", padx=10)

        # Rótulo para mostrar minas restantes e dicas
        self.minas_label = tk.Label(
            self, text="Minas Restantes: ", font=("Arial", 12))
        self.minas_label.pack()

        # Rótulo para mostrar as dicas restantes
        self.contador_dicas_label = tk.Label(
            self, text="Dicas disponíveis: ", font=("Arial", 12))
        self.contador_dicas_label.pack()

    def iniciar_jogo(self):
        """
        Inicia um novo jogo com a dificuldade especificada pelo jogador.
        """
        try:
            dificuldade = int(self.dificuldade_entry.get())
            if dificuldade <= 0 or dificuldade > 20:
                raise ValueError("O campo ficará muito grande se a dificuldade for maior que 20.")
            self.jogo = Jogo()
            self.jogo.iniciar_jogo(dificuldade)
            self.max_dicas = dificuldade
            self.max_bombas = dificuldade
            self.atualizar_contador_minas()
            self.atualizar_contador_dicas()
            self.criar_campo_minado()
            self.reset_button.config(state=tk.NORMAL)
            self.dificuldade_label.config(state="disabled")
            self.dificuldade_entry.config(state="disabled")
            self.atualizar_minas_label()
        except ValueError as ve:
            messagebox.showerror(
                "Erro", f"Digite um valor inteiro válido para a dificuldade (entre 1 e 20).\n{ve}")

    def criar_campo_minado(self):
        """
        Cria o campo minado na interface gráfica.
        """
        if self.botoes:
            for linha_botoes in self.botoes:
                for button in linha_botoes:
                    button.destroy()
            self.botoes = []
        for i in range(len(self.jogo.tabuleiro.campo_3)):
            linha_botoes = []
            for j in range(len(self.jogo.tabuleiro.campo_3[i])):
                button = tk.Button(
                    self.campo_frame,
                    font=("Arial", 12),
                    command=lambda linha=i, coluna=j: self.revelar_celula(linha, coluna),
                    bg=self.cor_botao,
                    fg=self.cor_numero)
                button.imagem_bomba_tk = self.imagem_bomba_tk
                button.grid(row=i, column=j, padx=1, pady=1, sticky="nsew")
                linha_botoes.append(button)
            self.botoes.append(linha_botoes)

    def atualizar_campo(self):
        """
        Atualiza o campo minado na interface gráfica.
        """
        if self.jogo:
            for i in range(len(self.jogo.tabuleiro.campo_3)):
                for j in range(len(self.jogo.tabuleiro.campo_3[i])):
                    self.botoes[i][j].config(text=self.jogo.tabuleiro.campo_3[i][j])

    def revelar_celula(self, linha, coluna):
        """
        Revela a célula selecionada pelo jogador.

        Args:
            linha (int): Índice da linha.
            coluna (int): Índice da coluna.
        """
        if self.jogo and not self.jogo.jogo_terminado:
            if self.jogo.tabuleiro.campo_3[linha][coluna] == "-":
                if self.jogo.tabuleiro.campo_2[linha][coluna] == "B":
                    self.jogo.jogo_terminado = True
                    self.mostrar_bomba(linha, coluna)
                    self.max_bombas -= 1
                    self.atualizar_contador_minas()
                    self.mostrar_mensagem_fim_de_jogo()
                elif self.jogo.tabuleiro.campo_2[linha][coluna] == "0":
                    self.jogo.revelar_celulas_adjacentes(linha, coluna)
                else:
                    minas_adjacentes = self.jogo.tabuleiro.campo_2[linha][coluna]
                    self.botoes[linha][coluna].config(text=minas_adjacentes)
                    self.jogo.tabuleiro.campo_3[linha][coluna] = minas_adjacentes
                if self.jogo.verificar_vitoria():
                    self.mostrar_mensagem_vitoria()

    def revelar_celulas_adjacentes(self, linha, coluna):
        """
        Revela todas as células adjacentes a uma célula vazia (sem minas ao redor).

        Args:
            linha (int): Índice da linha da célula.
            coluna (int): Índice da coluna da célula.
        """
        if not (0 <= linha < len(self.jogo.tabuleiro.campo_2)) or not (0 <= coluna < len(self.jogo.tabuleiro.campo_2[0])):
            return

        if self.jogo.tabuleiro.campo_3[linha][coluna] != "-":
            return

        minas_adjacentes = self.jogo.tabuleiro.campo_2[linha][coluna]
        self.jogo.tabuleiro.campo_3[linha][coluna] = minas_adjacentes
        self.botoes[linha][coluna].config(text=str(minas_adjacentes), bg="lightgray")

        if minas_adjacentes == 0:
            for i in range(linha - 1, linha + 2):
                for j in range(coluna - 1, coluna + 2):
                    if i != linha or j != coluna:
                        self.revelar_celulas_adjacentes(i, j)

    def mostrar_mensagem_fim_de_jogo(self):
        """
        Exibe uma mensagem de fim de jogo quando o jogador pisa em uma mina.
        """
        resposta = messagebox.askyesno("Fim de Jogo", "Você pisou em uma mina! Deseja reiniciar o jogo?")
        if resposta:
            self.reiniciar_jogo()
        else:
            self.quit()

    def mostrar_mensagem_vitoria(self):
        """
        Exibe uma mensagem de vitória quando o jogador vence o jogo.
        """
        resposta = messagebox.askyesno("Vitória", "Parabéns! Você venceu! Deseja reiniciar o jogo?")
        if resposta:
            self.reiniciar_jogo()
        else:
            self.destroy()

    def solicitar_dica(self):
        """
        Solicita uma dica para o jogador, revelando uma célula segura.
        """
        if self.max_dicas > 0:
            linha, coluna = self.jogo.obter_dica(self.jogo.tabuleiro)
            if linha is not None and coluna is not None:
                messagebox.showinfo("Dicas", f"Revelando célula segura: ({linha + 1}, {coluna + 1})")
                self.max_dicas -= 1
                self.atualizar_contador_dicas()
            else:
                messagebox.showinfo("Dicas", "Não há células seguras disponíveis no momento.")
        else:
            messagebox.showinfo("Dicas", "Você não tem mais dicas disponíveis.")

    def mostrar_dica(self, linha, coluna):
        """
        Destaca a célula segura sugerida como dica.

        Args:
            linha (int): Índice da linha da célula.
            coluna (int): Índice da coluna da célula.
        """
        self.botoes[linha][coluna].config(bg="green")

    def atualizar_contador_dicas(self):
        """
        Atualiza o contador de dicas na interface gráfica.
        """
        self.contador_dicas_label.config(text=f"Dicas disponíveis: {self.max_dicas}")

    def mostrar_bomba(self, linha, coluna):
        """
        Exibe a imagem da bomba na célula selecionada.

        Args:
            linha (int): Índice da linha da célula.
            coluna (int): Índice da coluna da célula.
        """
        self.botoes[linha][coluna].config(image=self.imagem_bomba_tk)
        self.botoes[linha][coluna].config(relief="sunken")

    def atualizar_contador_minas(self):
        """
        Atualiza o contador de minas restantes na interface gráfica.
        """
        self.minas_label.config(text=f"Minas Restantes: {self.max_bombas}")

    def reiniciar_jogo(self):
        """
        Reinicia o jogo atual.
        """
        self.dificuldade_entry.config(state="normal")
        self.dificuldade_entry.delete(0, tk.END)
        self.iniciar_button.config(state="normal")
        self.reset_button.config(state="disabled")
        self.max_dicas = 0
        self.max_bombas = 0
        self.atualizar_contador_dicas()
        self.atualizar_contador_minas()
        if self.botoes:
            self.jogo = None
            for linha_botoes in self.botoes:
                for button in linha_botoes:
                    button.destroy()
            self.botoes = []
        self.criar_campo_minado()

    def sair_jogo(self):
        """
        Sai do jogo e fecha a aplicação.
        """
        resposta = messagebox.askyesno("Sair", "Você tem certeza que deseja sair? A partida será encerrada.")
        if resposta:
            self.destroy()


if __name__ == "__main__":
    app = InterfaceGrafica()
    app.mainloop()