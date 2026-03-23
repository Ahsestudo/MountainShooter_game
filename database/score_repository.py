from .db import Database


class ScoreRepository:
    """Classe responsável por manipular os dados de pontuação no banco."""

    def __init__(self):
        """
        Inicializa o repositório de scores.

        Obtém a conexão com o banco de dados.
        """
        db = Database()
        self.conn = db.get_connection()

    def save(self, name, points):
        """
        Salva uma nova pontuação no banco de dados.

        :param name: Nome do jogador.
        :param points: Pontuação obtida.
        """
        cursor = self.conn.cursor()

        cursor.execute(
            "INSERT INTO score (name, points) VALUES (?, ?)",
            (name, points)
        )

        # Confirma a inserção no banco.
        self.conn.commit()

    def top10(self):
        """
        Retorna as 10 melhores pontuações.

        Ordena por maior pontuação e, em caso de empate,
        pela data mais antiga.

        :return: Lista de tuplas (name, points, date).
        """
        cursor = self.conn.cursor()

        cursor.execute("""
        SELECT name, points, date
        FROM score
        ORDER BY points DESC, date ASC
        LIMIT 10
        """)

        return cursor.fetchall()