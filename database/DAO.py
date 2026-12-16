from database.DB_connect import DBConnect
from model.gene import Gene
from model.interaction import Interaction


class DAO:

    @staticmethod
    def read_all_genes():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """SELECT id_gene, localizzazione
                   FROM classificazione
                   ORDER BY id_gene"""
        cursor.execute(query)

        result = []
        for row in cursor:
            g = Gene(**row)  # Gene(row["id_gene"], row["localizzazione"])
            result.append(g)

        cursor.close()
        conn.close()
        return result


    # Query "complessa": le interazioni tra due geni diversi, una sola volta per coppia.
    # LEAST e GREATEST ordinano i due id, così G1-G2 e G2-G1 finiscono nello stesso gruppo.
    @staticmethod
    def read_all_interactions(dizionario_geni):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """SELECT LEAST(id_gene1, id_gene2) AS id1,
                          GREATEST(id_gene1, id_gene2) AS id2,
                          MAX(correlazione) AS c
                   FROM interazione
                   WHERE id_gene1 <> id_gene2
                   GROUP BY id1, id2"""
        cursor.execute(query)

        result = []
        for row in cursor:
            gene1 = dizionario_geni[row["id1"]]
            gene2 = dizionario_geni[row["id2"]]
            i = Interaction(gene1, gene2, float(row["c"]))
            result.append(i)

        cursor.close()
        conn.close()
        return result
# 12344567

    # Query "semplice": tutte le righe di interazione così come sono nel database
    @staticmethod
    def read_all_raw_interactions():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """SELECT id_gene1, id_gene2, correlazione
                   FROM interazione"""
        cursor.execute(query)

        result = []
        for row in cursor:
            result.append(row)

        cursor.close()
        conn.close()
        return result
