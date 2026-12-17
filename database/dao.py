from database.DB_connect import DBConnect
from model.airport import Airport

class DAO:
    def __init__(self):
        pass

    @staticmethod
    def get_all_airports():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT * from airports a order by a.AIRPORT asc"""

        cursor.execute(query)

        for row in cursor:
            result.append(Airport(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_nodi(n_voli):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT a.STATE AS state 
        FROM airports a , flights f 
        WHERE f.ORIGIN_AIRPORT_ID = a.ID 
        GROUP BY a.STATE
        HAVING COUNT(*) >= %s
        ORDER BY a.STATE 
        
        """

        cursor.execute(query,(n_voli,))

        for row in cursor:
            result.append(row["state"])

        cursor.close()
        conn.close()
        return result
    @staticmethod
    def get_archi():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT a1.STATE AS state1, a2.STATE AS state2, COUNT(*) AS voli_tot 
                FROM flights f, airports a1, airports a2 
                WHERE  a1.ID = f.ORIGIN_AIRPORT_ID
                AND a2.ID = f.DESTINATION_AIRPORT_ID
                AND a1.STATE <> a2.STATE
                GROUP BY a1.STATE, a2.STATE 
                
                 

                """

        cursor.execute(query)

        for row in cursor:
            result.append((row["state1"], row["state2"], row["voli_tot"]))

        cursor.close()
        conn.close()
        return result
