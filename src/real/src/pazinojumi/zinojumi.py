#Kļūdas zinas.py
class ZinasKluda(Exception):
    """Neizdevās iegūt ziņas"""

class LapaKluda(Exception):
    """Neizdevās atvērt lapu"""

class SatursKluda(Exception):
    """Lapa atvērta, gaidītais saturs nav atrasts"""

class StopLietotajs(Exception):
    """Lietotājs apturēja"""


class KustibaKluda(Exception):
    """Traucēta kustība"""



class ZinasKluda(Exception):
    """Neizdevās iegūt ziņas"""