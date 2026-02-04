

class ValidationError(Exception):
    """Erori de validare a input-ului utilizatorului
    """
    def __init__(self, erori):
        self._erori = erori
        
    def get_all(self):
        return self._erori
    
    def append(self, err: str):
        self._erori.append(err)

class ExportError(Exception):
    """Erori la functionalitatea de export
    """
    def __init__(self, erori):
        self._erori = erori
        
    def get_all(self):
        return self._erori
    
    def append(self, err: str):
        self._erori.append(err)
        
        
class RepositoryError(Exception):
    """Erori la adaugarea in baza de date
    """
    def __init__(self, erori):
        self._erori = erori
        
    def get_all(self):
        return self._erori
    
    def append(self, err: str):
        self._erori.append(err)
        