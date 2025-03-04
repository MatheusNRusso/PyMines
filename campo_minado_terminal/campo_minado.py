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

class Jogo:
    def __init__(self):
        '''
        Inicializa o objeto Jogo, controlando o fluxo principal do jogo.
        '''
        self.start = True  # Controla se o jogo está em execução.
    
    def iniciar_jogo(self):
        '''
        Inicia o jogo Campo Minado e controla o loop principal do jogo.
        '''
        print("******** Campo Minado ********")
        while self.start:
            dificuldade = self.obter_entrada_valida("Digite um número inteiro referente à dificuldade do jogo (tamanho do campo): ")
            campo = self.criar_tabuleiro(dificuldade)
            self.processar_jogada(campo)
            jogar_novamente = input("Deseja jogar novamente? (S/N): ").lower()
            while jogar_novamente not in ["s", "n"]:
                print("Resposta inválida. Digite 'S' para jogar novamente ou 'N' para sair.")
                jogar_novamente = input("Deseja jogar novamente? (S/N): ").lower()
            if jogar_novamente == "n":
                self.start = False
    
    def criar_tabuleiro(self, tamanho):
        '''
        Cria um tabuleiro tamanho x tamanho com minas distribuídas aleatoriamente.
        
        Args:
            tamanho (int): Tamanho do tabuleiro (número de linhas e colunas).
        
        Returns:
            Tabuleiro: Um objeto Tabuleiro inicializado.
        '''
        tabuleiro = [["0" for _ in range(tamanho)] for _ in range(tamanho)]
        posicao_minas = random.sample(range(tamanho * tamanho), tamanho)
        for pos in posicao_minas:
            linha = pos // tamanho
            coluna = pos % tamanho
            tabuleiro[linha][coluna] = "B"
        return Tabuleiro(tabuleiro)
    
    def processar_jogada(self, campo):
        '''
        Processa a jogada do jogador, atualiza o estado do jogo e verifica vitória/derrota.
        
        Args:
            campo (Tabuleiro): O objeto Tabuleiro atual do jogo.
        '''
        campo_minado = False
        fim_jogo = False
        while not fim_jogo:
            campo.exibir_tabuleiro_visivel()
            try:
                linha, coluna = map(int, input("Digite as coordenadas x,y: ").split())
                linha -= 1
                coluna -= 1
                
                if 0 <= linha < len(campo.campo_1) and 0 <= coluna < len(campo.campo_1[0]):
                    if campo.campo_3[linha][coluna] != "-":
                        print("Essa célula já foi revelada. Escolha outra.")
                        continue
                    
                    campo.revelar_celula(linha, coluna)
                    if campo.campo_2[linha][coluna] == "B":
                        campo_minado = True
                        fim_jogo = True
                    else:
                        fim_jogo = campo.verificar_vitoria()
                else:
                    print("Coordenadas x,y inválidas. Digite novamente.")
            except ValueError:
                print("Entrada inválida. Digite as coordenadas x,y separadas por espaço, por exemplo '2 2'.")
        
        campo.exibir_tabuleiro_completo()
        if campo_minado:
            print("Você pisou em uma mina e explodiu. Quer tentar outra vez?")
        else:
            print("Parabéns! Você venceu e completou o campo minado!!!")
    
    def obter_entrada_valida(self, prompt):
        '''
        Solicita e valida uma entrada numérica do jogador.
        
        Args:
            prompt (str): A mensagem a ser exibida.
        
        Returns:
            int: O valor numérico inserido pelo jogador.
        '''
        while True:
            try:
                valor = int(input(prompt))
                return valor
            except ValueError:
                print("Digite um número inteiro válido.")

if __name__ == "__main__":
    jogo = Jogo()
    jogo.iniciar_jogo()