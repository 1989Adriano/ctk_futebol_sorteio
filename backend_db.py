import sqlite3

def get_db_connection():
    """Estabelece a conexão com o banco de dados SQLite."""
    return sqlite3.connect('futebol.db')

def setup_db():
    """Cria a tabela de jogadores caso ela ainda não exista no arquivo .db."""
    with get_db_connection() as conn:
        c = conn.cursor()
        # Define as colunas: ID (único), Nome e Pote (nível do jogador)
        c.execute('''
            CREATE TABLE IF NOT EXISTS jogadores (
                id INTEGER PRIMARY KEY,
                nome TEXT NOT NULL,
                pote INTEGER NOT NULL
            )
        ''')
        conn.commit()

def add_jogador_db(nome, pote):
    """Insere um novo jogador no banco de dados, salvando o nome sempre em MAIÚSCULO."""
    try:
        with get_db_connection() as conn:
            c = conn.cursor()
            nome_upper = nome.upper() # Padroniza para evitar nomes mistos
            c.execute("INSERT INTO jogadores (nome, pote) VALUES (?, ?)", (nome_upper, pote))
            conn.commit()
            return True
    except sqlite3.Error as e:
        print(f"Erro no BD ao adicionar jogador: {e}") 
        return False

def delete_jogador_db(jogador_id):
    """Remove um jogador permanentemente através do seu ID único."""
    try:
        with get_db_connection() as conn:
            c = conn.cursor()
            c.execute("DELETE FROM jogadores WHERE id = ?", (jogador_id,))
            conn.commit()
            return True
    except sqlite3.Error as e:
        print(f"Erro no BD ao excluir jogador: {e}")
        return False

def update_pote_db(jogador_id, novo_pote):
    """Atualiza o nível (pote) de um jogador específico."""
    try:
        with get_db_connection() as conn:
            c = conn.cursor()
            c.execute("UPDATE jogadores SET pote = ? WHERE id = ?", (novo_pote, jogador_id))
            conn.commit()
            return True
    except sqlite3.Error as e:
        print(f"Erro no BD ao atualizar pote: {e}")
        return False

def get_all_jogadores_db():
    """Retorna todos os jogadores ordenados por Pote (nível) e depois por Nome."""
    with get_db_connection() as conn:
        c = conn.cursor()
        # A ordenação garante que as Listboxes na interface fiquem organizadas
        c.execute("SELECT id, nome, pote FROM jogadores ORDER BY pote ASC, nome ASC")
        jogadores = c.fetchall()
    return jogadores
