# PyMines - Projeto Acadêmico

## Descrição do Projeto

Este projeto consiste na implementação do clássico jogo **Campo Minado** em Python como parte de uma avaliação acadêmica. O objetivo é desenvolver uma versão funcional do jogo no terminal (AD1) e, posteriormente, adicionar uma interface gráfica utilizando a biblioteca `Tkinter` (AD2).

O Campo Minado é um jogo de lógica onde o jogador deve revelar células de um tabuleiro sem acionar minas ocultas. O jogo termina quando o jogador encontra todas as células seguras ou aciona uma mina.

---

## Estrutura do Projeto

```
PyMines/
├── campo_minado_terminal/       # Pasta da versão no terminal (AD1)
│   ├── campo_minado.py          # Código principal do jogo no terminal
│   ├── jogo.py                  # Módulo principal do jogo
│   ├── tabuleiro.py             # Módulo do tabuleiro do jogo
│   └── main.py                  # Alternativa para executar o jogo no terminal
├── campo_minado_interface/      # Pasta da interface gráfica (AD2)
│   ├── campo_grafico.py         # Código da interface gráfica
│   ├── campo_minado.py          # Módulo do jogo (lógica)
│   └── bomba.png                # Imagem da mina para a interface gráfica
├── .gitignore                   # Arquivo para ignorar arquivos no Git
├── LICENSE                      # Licença do projeto (MIT)
└── README.md                    # Documentação do projeto
```

---

## Dependências

- **Python 3.x**: Necessário para executar o projeto.
- **Tkinter**: Biblioteca padrão do Python para a interface gráfica (geralmente já instalada com o Python).
- **PIL (Pillow)**: Para manipulação de imagens na interface gráfica (necessário apenas para AD2).
  Instale com:
  ```bash
  pip install pillow
  ```

---

## Como Executar o Jogo

### Passos para Execução

1. Clone este repositório:
   ```bash
   git clone https://github.com/MatheusNRusso/PyMines.git
   cd PyMines
   ```

2. **Versão no Terminal (AD1)**:
   - Navegue até a pasta `campo_minado_terminal`:
     ```bash
     cd campo_minado_terminal
     ```
   - Execute o jogo de uma das seguintes maneiras:
     - Usando `campo_minado.py`:
       ```bash
       python campo_minado.py
       ```
     - Usando `main.py`:
       ```bash
       python main.py
       ```

3. **Versão com Interface Gráfica (AD2)**:
   - Navegue até a pasta `campo_minado_interface`:
     ```bash
     cd campo_minado_interface
     ```
   - Execute o jogo:
     ```bash
     python campo_grafico.py
     ```

---

## Funcionalidades Implementadas

### **AD1: Versão no Terminal**
- Geração de um tabuleiro com minas aleatórias.
- Revelação de células e exibição do número de minas adjacentes.
- Verificação de vitória ou derrota.
- Tratamento de erros para entradas inválidas do usuário.

### **AD2: Interface Gráfica**
- Tabuleiro visual interativo com botões.
- Revelação de células e exibição de minas adjacentes.
- Mensagens de vitória/derrota.
- Uso de imagens para representar as minas.

---

## Futuras Melhorias

- Adicionar níveis de dificuldade (fácil, médio, difícil).
- Implementar um sistema de pontuação ou tempo.
- Adicionar suporte para salvar e carregar partidas.
- Melhorar a interface gráfica com animações e efeitos sonoros.

---

## Autor

- **Nome**: Matheus Nogueira Russo
- **Curso**: Tecnologia em Sistemas de Computação
- **Instituição**: UFF (Universidade Federal Fluminense)
- **Contato**: matheusnrs@id.uff.br
---

## Licença

Este projeto está licenciado sob a [MIT License](https://opensource.org/licenses/MIT). Isso significa que você pode usar, modificar e distribuir o código livremente, desde que mantenha os créditos ao autor original.

---

## Observações

- A versão inicial do jogo (AD1) foi desenvolvida para funcionar exclusivamente no terminal, garantindo simplicidade e foco nas regras básicas do Campo Minado.
- A segunda etapa (AD2) adicionou uma camada visual ao jogo, melhorando a experiência do usuário e demonstrando habilidades em programação gráfica.


