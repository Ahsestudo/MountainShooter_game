import sqlite3


class Database:
    """Classe responsável pela conexão e estrutura do banco de dados."""

    def __init__(self):
        """
        Inicializa a conexão com o banco de dados.

        Cria o arquivo 'game.db' caso não exista e garante
        que as tabelas necessárias sejam criadas.
        """
        self.conn = sqlite3.connect("game.db")
        self.create_tables()

    def create_tables(self):
        """
        Cria as tabelas do banco de dados, se ainda não existirem.

        Neste caso, cria a tabela de pontuação (score).
        """
        cursor = self.conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS score (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            points INTEGER,
            date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        # Salva as alterações no banco de dados.
        self.conn.commit()

    def get_connection(self):
        """
        Retorna a conexão ativa com o banco de dados.

        :return: Objeto de conexão sqlite3.
        """
        return self.conn