from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def get_all_stazioni():
        conn = DBConnect.get_connection()
        if conn is None:
            return []

        cursor = None
        try:
            #creo un cursore che restituisca i risultati sottoforma di dizionario
            cursor = conn.cursor(dictionary=True)
            query = """SELECT * FROM stazione""" #recupero tutte le righe della tabella
            cursor.execute(query) #eseguo la query

            results = []
            for row in cursor: #scorro i risultati
                results.append(row)

            stazioni = []
            for row in results:
                row["attiva"] = bool(row["attiva"]) #prendo il valore associato alla chiave "attiva" e lo trasformo in un booleano
                stazione = Stazione(**row) #trasformo ogni riga in un oggetto della classe Stazione
                stazioni.append(stazione)
            return stazioni #restituisco la lista di oggetti

        finally:
            if cursor is not None:
                cursor.close()
            conn.close()

    @staticmethod
    def get_all_tratte():
        conn = DBConnect.get_connection()
        if conn is None:
            return []

        cursor = None
        try:
            #creo un cursore che restituisca i risultati sottoforma di dizionario
            cursor = conn.cursor(dictionary=True)
            query = """SELECT * FROM tratta""" #recupero tutte le righe della tabella
            cursor.execute(query) #eseguo la query

            results = []
            for row in cursor: #scorro i risultati
                results.append(row)

            tratte = []
            for row in results:
                tratta = Tratta(**row) #trasformo ogni riga in un oggetto della classe Tratta
                tratte.append(tratta)
            return tratte #restituisco la lista di oggetti

        finally:
            if cursor is not None:
                cursor.close()
            conn.close()