from database.DB_connect import DBConnect
from model.stazione import Stazione

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO

    @staticmethod
    def get_all_stazioni() -> dict[int, Stazione] | None:
        """
        Restituisce tutte le stazioni
        :return: dizionario {id: Stazione}
        """
        cnx = DBConnect.get_connection()
        result = {}
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT * FROM stazione """
        try:
            cursor.execute(query)
            for row in cursor:
                stazione = Stazione(
                    id=row["id"],
                    nome=row["nome"],
                    localita=row["localita"],
                    altitudine=row["altitudine"],
                    binari=row["binari"],
                    attiva=row["attiva"]
                )
                result[stazione.id] = stazione
        except Exception as e:
            print(f"Errore durante la query get_all_stazioni: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_tratte_fino_ad_anno(anno: int) -> list | None:
        """
        Restituisce le tratte inaugurate fino all'anno indicato (compreso)
        :return: lista di dizionari [{"id_stazione1": ..., "id_stazione2": ...}]
        """
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT id_stazione1, id_stazione2
                        FROM tratta
                        WHERE anno <= %s """
        try:
            cursor.execute(query, (anno,))
            for row in cursor:
                result.append({
                    "id_stazione1": row["id_stazione1"],
                    "id_stazione2": row["id_stazione2"]
                })
        except Exception as e:
            print(f"Errore durante la query get_tratte_fino_ad_anno: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result
