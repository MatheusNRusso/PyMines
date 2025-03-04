#jogo.py
import random
from tabuleiro import Tabuleiro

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