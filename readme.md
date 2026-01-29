============================================================
           SISTEMA DE SORTEIO DE TIMES PRO
============================================================

1. INFORMAÇÕES GERAIS
------------------------------------------------------------
Este software foi desenvolvido exclusivamente para fins de ESTUDO E APRENDIZADO. 
O projeto tem como objetivo aplicar conceitos práticos de programação, incluindo:

* DESENVOLVIMENTO DE GUI: Uso da biblioteca CustomTkinter para interfaces 
  modernas com suporte a Dark Mode e bordas arredondadas.
* BANCO DE DADOS: Implementação de persistência local utilizando SQLite3 
  para armazenamento seguro da lista de jogadores.
* ARQUITETURA: Divisão de responsabilidades entre lógica de interface (Main) 
  e lógica de dados (Backend).
* UX/UI: Foco em usabilidade com atalhos de teclado (Enter) e eventos de 
  mouse (Double Click).

2. BUSINESS RULES (REGRAS DE NEGÓCIO)
------------------------------------------------------------
O sistema foi projetado para resolver o problema comum de times desequilibrados 
em partidas de futebol. As seguintes regras foram implementadas:

A. CLASSIFICAÇÃO TÉCNICA (POTES):
   Os jogadores devem ser cadastrados em um de 4 níveis (Potes 1 a 4). 
   O Pote 1 representa os jogadores de maior nível técnico, enquanto o 
   Pote 4 representa jogadores casuais.

B. ALGORITMO DE EQUILÍBRIO (SORTEIO):
   O sorteio não é puramente aleatório. O sistema utiliza uma lógica de 
   distribuição alternada por categoria:
   - Primeiro, embaralha-se os jogadores do Pote 1 e distribui-se um para 
     cada equipe.
   - O processo se repete com os Potes 2, 3 e 4 sucessivamente.
   - Isso garante que a "força técnica" seja distribuída de forma igualitária 
     entre todos os times.

C. SELEÇÃO DINÂMICA DE PRESENTES:
   O banco de dados mantém todos os jogadores salvos, mas o sorteio só 
   considera os jogadores selecionados manualmente na interface. Isso permite 
   gerenciar faltas de última hora sem precisar excluir jogadores do banco.

D. CUSTOMIZAÇÃO VISUAL:
   O usuário pode definir as cores de cada time antes do sorteio. O resultado 
   gera "Cards" visuais com a cor correspondente, facilitando a identificação 
   dos uniformes no dia do jogo.

3. REQUISITOS DO SISTEMA
------------------------------------------------------------
* Python 3.10 ou superior.
* Biblioteca CustomTkinter (instalação via: pip install customtkinter).
* Arquivo backend_db.py presente no mesmo diretório.

============================================================
Desenvolvido para fins educacionais.
