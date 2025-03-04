#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import random

class Tabuleiro:
    def __init__(self, matriz):
        '''
        Inicializa o Tabuleiro com o campo_1, campo_2 e campo_3 a partir da matriz fornecida.
        
        Args:
            matriz (list): Matriz n x n que represnta o campo do Tabuleiro.

        '''
        self.campo_1 = matriz
        self.campo_2 = self.soma_vizinhos(matriz)
        self.campo_3 = self.adiciona_linhas(matriz)
        
    def soma_vizinhos(self, matriz):
        '''
        Calcula o campo_2 do Tabuleiro, contando as minas vizinhas para cada x,y posicao do Campo
        ----------
        matriz (list):
            O campo do tabuleiro original.

        Returns
        -------
        matriz_3 (list):
            Uma nova matriz representando o campo_2 com as contagens das minas vizinhas.
        
        '''
        matriz_3 = list()
        for lin in range(len(matriz)):
            linha = list()
            for col in range(len(matriz[lin])):
                if matriz[lin][col] == "B":
                    linha.append("B")
                    continue
                soma = sum(1 for i in range(lin - 1, lin + 2) for j in range(col - 1, col + 2) if 0 <= i < len(matriz) and 0 <= j < len(matriz[0]) and matriz[i][j] == "B")
                linha.append(soma)
            matriz_3.append(linha)
        return matriz_3
    
    def adiciona_linhas(self, matriz):
        '''
        Cria e retorna uma nova matriz com as mesmas dimensoes do Tabuleiro original, preenchida com "-".
        ----------
        matriz (list):
            A matriz do tabuleiro original.

        Returns
        -------
        matriz_2 (list):
            Uma nova matriz preenchida com "-" que representa o campo_3.

        '''
        matriz_2 = list()
        for lin in range(len(matriz)):
            linha = list()
            for col in range(len(matriz[lin])):
                linha.append("-")
            matriz_2.append(linha)
        return matriz_2
    
    def verifica_matriz(self, i, j):
        '''
        Verifica o campo_3 com os valores do campo_2 para as coordenadas especificas.
        ----------
        i (int): 
            indice linha.
        j (int):
            indice coluna.

        Returns
        -------
        None.

        '''
        self.campo_3[i][j] = self.campo_2[i][j]
    def verifica_mina(self):
        '''
        Verifica se todas as celulas seguras forma reveladas no campo_3.

        Returns
        -------
        bool:
            True se todas as celulas seguras forma reveladas, False se contrario.

        '''
        qtd_minas = sum(1 for lin in self.campo_3 for col in lin if col == "-")
        return qtd_minas == 0
    
    def mostrar_campo_atual(self):
        '''
        Mostra o estado atual do campo minado.

        Returns
        -------
        None.

        '''
        print("******** Campo Minado Atual ********")
        for i in self.campo_3:
            for j in i:
                print(j, end= " ")
            print()
    
    def mostrar_campo_final(self):
        '''
        Mostra o estado do campo minado ao final do jogo.

        '''
        print("******** Campo Minado Final ********")
        for i in self.campo_2:
            for j in i:
                print(j, end= " ")
            print()
    
class Jogo:
    def __init__(self):
        '''
        Inicializa o objeto Jogo, controlando o fluxo do jogo.
        
        '''
        self.start = True
    
    def jogar(self):
        '''
        Inicia o jogo campo minado e controla o loop principal do jogo.
        
        '''
        print("******** Campo Minado ********")
        while self.start:
            dificuldade = self.jogada_valida("Digite um número inteiro referente a dificuldade do jogo(tamanho do campo e quantidade de minas): ")
            campo = self.tabuleiro_inicial(dificuldade)
            self.jogada(campo)

            jogar_novamente = input("Deseja jogar novamente? (S/N): ").lower()
            while jogar_novamente not in["s", "n"]:
                print("Resposta errada. Digite 'S' para jogar novamente ou 'N' para sair do jogo.")
                jogar_novamente = input("Deseja jogar novamente? (S/N): ").lower()
            if jogar_novamente.lower() == 'n':
                self.start = False
    
    def tabuleiro_inicial(self, tamanho):
        '''
        Cria uma  matriz tamanho x tamanho com o mesmo número/tamanho de minas aleatoriamente distribuídas.  
        
        '''
        tabuleiro = [[0 for _ in range(tamanho)] for _ in range(tamanho)]
        posicao_minas = random.sample(range(tamanho * tamanho), tamanho)
        for pos in posicao_minas:
            linha = pos // tamanho
            coluna = pos % tamanho
            tabuleiro[linha][coluna] = "B"
        return Tabuleiro(tabuleiro)
    
    def jogada(self, campo):
        '''
        Controla a jogada do jogador e atualiza o estado do jogo.

        campo (Tabuleiro): 
            Campo Minado atual do jogo.
        
        '''
        campo_minado = False
        fim_jogo = False

        while not fim_jogo:
            campo.mostrar_campo_atual()
            try:
                linha, coluna = map(int, input("Digite as coordenadas x,y: ").split())
                linha -= 1
                coluna -= 1
                
                if 0 <= linha < len(campo.campo_1) and 0 <= coluna < len(campo.campo_1[0]):
                    campo.verifica_matriz(linha, coluna)
                    if campo.campo_2[linha][coluna] == "B": 
                        campo_minado = True
                        fim_jogo = True
                    else:
                        fim_jogo = campo.verifica_mina() 
                else:
                    print("Coordenadas x,y inválidas. Digite novamente.")
            except ValueError:
                print("Entrada inválida. Digite as coordenadas x,y separadas por espaço, por exemplo '2 2'.")
        campo.mostrar_campo_final()
        if (campo_minado):
            print("Você pisou em uma mina e explodiu. Quer tentar outra vez?")
        else:
            print("Parabens! Você venceu e completou o campo minado!!!")

    def jogada_valida(self, prompt):

        '''
        Solicita e valida uma entrada numérica do jogador.

        prompt (str): 
            A mensagem a ser exibida.

        Returns:
        valor (int):
            O valor numérico inserido pelo jogador.

        '''

        while True:
            try:
                valor = int(input(prompt))
                return valor
            except ValueError:
                print("Digite um número inteiro válido.")

if __name__ == "__main__":
    jogo = Jogo()
    jogo.jogar()
