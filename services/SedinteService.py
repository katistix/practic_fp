from datetime import date, datetime, timedelta
from domain.sedinta import Sedinta
from errors.errors import ExportError, RepositoryError, ValidationError
from repos.SedinteRepo import SedinteRepo
from utils.date_utils import is_tomorrow


class SedinteService:
    def __init__(self, repo: SedinteRepo):
        self._repo = repo

    def get_tomorrow(self)->list[Sedinta]:
        """Preia doar sedintele din data de maine

        Returns:
            list[Sedinta]: Sedintele de maine
        """
        
        day = datetime.date(datetime.today() + timedelta(days=1)).day
        month = datetime.date(datetime.today() + timedelta(days=1)).month
        tomorrow_date = date(year=1900,month=month,day=day)
        sedinte = self._get_day(tomorrow_date)
        # sortare dupa ora
        sedinte_sorted = sorted(sedinte, key=lambda s: s.get_ora())

        return sedinte_sorted
    
    def _get_day(self, data: date) -> list[Sedinta]:
        """Preia doar sedintele dintr-o zi anume

        Args:
            date (date): ziua din care sa se ia sedintele

        Returns:
            list[Sedinta]: sedintele din acea zi
        """
        
        sedinte = self._repo.get_all()
        filtrate: list[Sedinta] = []
        for sedinta in sedinte:
            if sedinta.get_data() == data:
                filtrate.append(sedinta)
        
        return filtrate
    
    def get_next_n_days(self, start: datetime, day_count: int) -> list[list[Sedinta]]:
        """Preia o lisa cu de liste cu urmatoarele n zile de sedinte

        Args:
            day_count (int): cate zile

        Returns:
            list[list[Sedinta]]: lista de liste de sedinte
        """
        
        days: list[list[Sedinta]] = []
        
        for i in range(1, day_count+1):
            day = datetime.date(start + timedelta(days=i)).day
            month = datetime.date(start + timedelta(days=i)).month
            computed_date = date(year=1900,month=month,day=day)
            sedinte = self._get_day(computed_date)
            days.append(sedinte)
            
        return days
            

    def add_sedinta(self,data_str:str,ora_str:str,subiect_str:str,extraordinara_str:str):
        """Adauga o sedinta in baza de date

        Args:
            data_str (str): data sedintei in format dd:MM
            ora_str (str): ora sedintei in format hh:mm
            subiect_str (str): subiectul sedintei
            extraordinara_str (str): daca este extraordinara sau nu

        Raises:
            ValidationError: Daca datele introduse nu respecta formatul impus de validator
        """
        # Data validation
        erori = []
        data = date(2000,1,1)
        try:
            data = datetime.strptime(data_str, "%d.%m").date()
        except:
            erori.append("Data invalida!")
        
        ora = datetime.today().time()
        try:
            ora = datetime.strptime(ora_str, "%H:%M").time()
        except:
            erori.append("Ora invalida!")
            
        extra = False
        if extraordinara_str.strip().lower() == 'n':
            extra = False
        elif extraordinara_str.strip().lower() == 'y':
            extra = True
        else:
            erori.append("Raspunsul de la extraordinara trebuia sa fie y sau n!")
            
        if len(erori)!=0:
            raise ValidationError(erori)
        
        sedinta = Sedinta(data,ora,subiect_str,extra)

        # Make sure this doesn't exist
        sedinte = self._repo.get_all()
        ok = True
        for s in sedinte:
            if s.get_subiect() == sedinta.get_subiect() and s.get_extraordinara() == sedinta.get_extraordinara():
                ok = False
                
        if not ok:
            raise RepositoryError(["Nu pot exista doua sedinte pe acelasi subiect de acelasi fel"])
        
        self._repo.add(sedinta)
        
        
    def export(self, file_path: str, filtru: str):
        """
        Exporta sedintele care contin `filtru` in subiect intr-un fisier dat de utilizator.
        
        :param file_path: fisierul unde sa salvam
        :type file_path: str
        :param filtru: filtrul aplicat subiectelor
        :type filtru: str
        """
        sedinte = self._repo.get_all()
        to_export: list[Sedinta] = []
        for sedinta in sedinte:
            if filtru in sedinta.get_subiect():
                to_export.append(sedinta)
                
        # Sortare in functie de datetime
        sorted_export = sorted(to_export, key=lambda s: s.get_ora())
        
        # Scrie in fisier
        try:
            with open(file_path, "w") as f:
                for sedinta in sorted_export:
                    f.write(str(sedinta) + "\n")
        except:
            raise ExportError(["Eroare la export!"])
        
        return len(sorted_export)