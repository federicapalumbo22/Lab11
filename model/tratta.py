from dataclasses import dataclass
import datetime

@dataclass
class Tratta: #rappresenta un collegamento tra due stazioni
    id: int
    id_stazione1 : int
    id_stazione2 : int
    distanza : float
    tipo : str
    durata : datetime.timedelta
    anno : int