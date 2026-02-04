from datetime import date, time

class Sedinta:
    """Data object care reprezinta o Sedinta
    """
    
    def __init__(self, data: date, ora: time, subiect: str, extraordinara: bool):
        self._data = data
        self._ora = ora
        self._subiect = subiect
        self._extraordinara = extraordinara
        
        
        
    def __str__(self) -> str:
        return f"Sedinta(data='{self._data}',ora='{self._ora}', subiect='{self._subiect}', ora='{self._ora}', extraordinara='{self._extraordinara}')"
        
    # Getters
    def get_data(self)->date:
        return self._data
    
    def get_ora(self)->time:
        return self._ora
    
    def get_subiect(self)->str:
        return self._subiect
    
    def get_extraordinara(self)->bool:
        return self._extraordinara