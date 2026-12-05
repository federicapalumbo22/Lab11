from dataclasses import dataclass

@dataclass
class Stazione: #rappresenta un nodo del grafo
    id : int
    nome : str
    localita : str
    altitudine : float
    binari : int
    attiva : bool

    #aggiungo str per rendere più facile da comprendere la stampa delle stazioni
    def __str__(self):
        return f"[{self.id}] {self.nome} ({self.localita})"

    def __hash__(self):
        return hash(self.id)