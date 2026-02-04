from domain.sedinta import Sedinta
from datetime import date, datetime

class SedinteRepo:
    def __init__(self, database_path: str):
        self._sedinte = []
        
        self._database_path = database_path
        
        self.__load_data()
    
    
    def get_all(self)->list[Sedinta]:
        return self._sedinte
    
    def add(self,sedinta:Sedinta):
        self._sedinte.append(sedinta)
        self.__store_data()
    
    
    # dd.MM,hh:mm,subiect,tip
    def _str_to_obj(self, sedinta_string: str)->Sedinta:
        """Conversie din CSV in obiect Sedinta

        Args:
            sedinta_string (str): string-ul stocat in baza de date

        Returns:
            Sedinta: Obiectul Sedinta
        """
        sedinta_string = sedinta_string.strip()
        parts = sedinta_string.split(",")
        data_string = parts[0]
        data = datetime.strptime(data_string, "%d.%m").date()
        ora_string = parts[1]
        ora = datetime.strptime(ora_string, "%H:%M").time()
        subiect = parts[2]
        extraordinara = False
        if parts[3] == "True":
            extraordinara = True
        
        sedinta = Sedinta(data, ora, subiect, extraordinara)
        
        return sedinta
        
        
    def _obj_to_str(self, sedinta: Sedinta)->str:
        """Conversie din obiect in string CSV

        Args:
            sedinta (Sedinta): Obiectul sedinta

        Returns:
            str: string-ul stocat in baza de date
        """
        return f"{sedinta.get_data().day}.{sedinta.get_data().month},{sedinta.get_ora().hour}:{sedinta.get_ora().minute},{sedinta.get_subiect()},{sedinta.get_extraordinara()}\n"
    
    
    def __load_data(self):
        """incarca datele din fisierul baza de date
        """
        with open(self._database_path, "r") as f:
            lines = f.readlines()
            for line in lines:
                sedinta = self._str_to_obj(line)
                self._sedinte.append(sedinta)
    
    def __store_data(self):
        """stocheaza datele in fisierul baza de date
        """
        with open(self._database_path, "w") as f:
            for sedinta in self._sedinte:
                # store it to the file
                sedinta_string = self._obj_to_str(sedinta)
                f.write(sedinta_string)