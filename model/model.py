import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        self._aereoporti = {}
        self._state_nodi = []
        self._state_archi = []
        self.G = nx.DiGraph()
        self.get_aereoporti()
        self.cammino_migliore = []
        self.peso_migliore = -1


    def get_aereoporti(self):
        aereoporti_lista =  DAO.get_all_airports()
        for a in aereoporti_lista:
            self._aereoporti[a.ID] = a

    def get_state_nodi(self,min_voli):
        self._state_nodi.clear()
        state_nodi_lista = DAO.get_nodi(min_voli)
        for s in state_nodi_lista:
            self._state_nodi.append(s)

    def get_state_archi(self):
        self._state_archi.clear()
        state_archi_lista = DAO.get_archi()
        for lista in state_archi_lista:

            self._state_archi.append(lista)

    def build_graph(self, min_voli):
        self.G.clear()
        self.get_state_nodi(min_voli)
        self.get_state_archi()
        self.G.add_nodes_from(self._state_nodi)
        for lista in self._state_archi:
            s1 = lista[0]
            s2 = lista[1]
            voli = lista[2]
            if s1 in self._state_nodi and s2 in self._state_nodi:
                self.G.add_edge(s1,s2,weight=voli)

    def get_numero_nodi(self):
        return self.G.number_of_nodes()

    def get_numero_archi(self):
        return self.G.number_of_edges()

    def get_stati_raggiungibili(self,selezionato):
        result = []
        vicini = self.G.neighbors(selezionato)
        for vicino in vicini:
            peso = int(self.G[selezionato][vicino]["weight"])
            result.append((vicino,peso))

        return result

    def cerca_itinerario(self,stato_i, num_stati):

        self.cammino_migliore = []
        self.peso_migliore = -1

        self.ricorsione(stato_i, num_stati, stato_i ,[stato_i], 0)

        return



    def ricorsione(self, stato_i, num_stati ,ultimo_stato, lista_parziale : list, peso_tot : int):
        if ultimo_stato == stato_i and len(lista_parziale) == num_stati + 1:
            if peso_tot > self.peso_migliore:
                self.peso_migliore = peso_tot
                self.cammino_migliore = lista_parziale.copy()
            return
        for v in self.G.neighbors(ultimo_stato):
            if ((v not in lista_parziale and len(lista_parziale)) < num_stati or
                    (v == stato_i and len(lista_parziale) == num_stati)):
                peso = int(self.G[ultimo_stato][v]["weight"])

                lista_parziale.append(v)

                self.ricorsione(
                    stato_i, num_stati, v, lista_parziale, peso_tot + peso
                )

                lista_parziale.pop()









