import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        self.G = nx.Graph() #creo un nuovo grafo vuoto
        stazioni = DAO.get_all_stazioni() #recupero tutte le stazioni dal database
        tratte = DAO.get_all_tratte() #recupero tutte le tratte dal database

        for t in tratte: #scorro tutte le tratte
            if t.anno <= year: #se l'anno della tratta è <= all'anno scelto cerco le due stazioni
                stazione1 = None
                stazione2 = None
                for s in stazioni: #confronto l'id della stazione con i due id contenuti nella tratta
                    if s.id == t.id_stazione1:
                        stazione1 = s
                    if s.id == t.id_stazione2:
                        stazione2 = s
                if stazione1 is not None and stazione2 is not None:
                    self.G.add_edge(stazione1, stazione2)

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return sorted(self.G.nodes(), key=lambda s: s.id)

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        return self.G.degree(node)

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return nx.number_connected_components(self.G)

    #differenza tra dfs e bfs
    #DFS va in profondità lungo un percorso, poi torna indietro
    #BFS visita prima tutti i nodi più vicini, poi si allontana progressivamente
    def get_reachable_dfs_tree(self, start):
        nodi = list(nx.dfs_tree(self.G, start).nodes())
        nodi = nodi[1:]
        return nodi
    def get_reachable_bfs_tree(self, start):
        nodi = list(nx.bfs_tree(self.G, start).nodes())
        nodi = nodi[1:]
        return nodi

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        a = self.get_reachable_dfs_tree(start)
        b = self.get_reachable_bfs_tree(start)
        return a