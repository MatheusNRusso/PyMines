import random

class Tabuleiro:
    def __init__(self, matriz):
        '''
        Inicializa o Tabuleiro com três campos:
        - campo_1: O tabuleiro original com minas ("B") e células vazias ("0").
        - campo_2: Um tabuleiro com números indicando quantas minas existem ao redor de cada célula.
        - campo_3: O estado visível para o jogador, inicialmente preenchido com "-" (células ocultas).
        
        Args:
            matriz (list): Matriz n x n que representa o campo original do tabuleiro.
        '''
        self.campo_1 = matriz  # Campo original com as minas ("B") e células vazias ("0").
        self.campo_2 = self.calcular_minas_vizinhas(matriz)  # Calcula as minas vizinhas.
        self.campo_3 = self.criar_campo_oculto(matriz)  # Cria o campo oculto para o jogador.
    
    def calcular_minas_vizinhas(self, matriz):
        '''
        Calcula o número de minas vizinhas para cada célula no tabuleiro.
        
        Args:
            matriz (list): A matriz do tabuleiro original.
        
        Returns:
            list: Uma nova matriz representando o campo_2 com as contagens das minas vizinhas.
        '''
        matriz_3 = list()
        for lin in range(len(matriz)):
            linha = list()
            for col in range(len(matriz[lin])):
                if matriz[lin][col] == "B":
                    linha.append("B")  # Se a célula é uma mina, mantém como "B".
                    continue
                soma = sum(1 for i in range(lin - 1, lin + 2) for j in range(col - 1, col + 2)
                           if 0 <= i < len(matriz) and 0 <= j < len(matriz[0]) and matriz[i][j] == "B")
                linha.append(soma)  # Conta as minas vizinhas.
            matriz_3.append(linha)
        return matriz_3
    
    def criar_campo_oculto(self, matriz):
        '''
        Cria e retorna uma nova matriz com as mesmas dimensões do tabuleiro original,
        preenchida com "-" para representar células ocultas.
        
        Args:
            matriz (list): A matriz do tabuleiro original.
        
        Returns:
            list: Uma nova matriz preenchida com "-" que representa o campo_3.
        '''
        matriz_2 = list()
        for lin in range(len(matriz)):
            linha = list()
            for col in range(len(matriz[lin])):
                linha.append("-")  # Preenche todas as células com "-".
            matriz_2.append(linha)
        return matriz_2
    
    def revelar_celula(self, i, j):
        '''
        Revela o conteúdo de uma célula específica no campo visível (campo_3),
        atualizando-a com o valor correspondente do campo_2.
        
        Args:
            i (int): Índice da linha.
            j (int): Índice da coluna.
        '''
        self.campo_3[i][j] = self.campo_2[i][j]
    
    def verificar_vitoria(self):
        '''
        Verifica se todas as células seguras foram reveladas.
        
        Returns:
            bool: True se todas as células seguras foram abertas, False caso contrário.
        '''
        for i in range(len(self.campo_3)):
            for j in range(len(self.campo_3[i])):
                if self.campo_3[i][j] == "-" and self.campo_1[i][j] != "B":
                    return False  # Ainda há células seguras ocultas.
        return True  # Todas as células seguras foram reveladas.
    
    def exibir_tabuleiro_visivel(self):
        '''
        Exibe o estado atual do tabuleiro visível para o jogador (campo_3).
        '''
        print("******** Campo Minado Atual ********")
        for linha in self.campo_3:
            for celula in linha:
                print(celula, end=" ")  # Exibe cada célula do campo_3.
            print()
    
    def exibir_tabuleiro_completo(self):
        '''
        Exibe o estado final do tabuleiro, revelando todas as minas e números de minas vizinhas.
        '''
        print("******** Campo Minado Final ********")
        for i in range(len(self.campo_1)):
            for j in range(len(self.campo_1[i])):
                if self.campo_1[i][j] == "B":
                    print("B", end=" ")  # Revela as minas.
                else:
                    print(self.campo_2[i][j], end=" ")  # Exibe o número de minas vizinhas.
            print()