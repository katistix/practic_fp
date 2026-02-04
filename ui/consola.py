

from datetime import date, datetime
from errors.errors import ExportError, RepositoryError, ValidationError
from services.SedinteService import SedinteService


class Consola:
    def __init__(self, service: SedinteService):
        self._service = service
        self._set_date: date | None = None
    
    
    def _print_tomorow(self):
        tomorrow_list = self._service.get_tomorrow()
        print("Sedinte de maine: ")
        for sedinta in tomorrow_list:
            print(sedinta)
            
        print("\n\n")
        
    def _seteaza_data(self):
        data_string = input("data (dd.MM): ")
        try:
            data = datetime.strptime(data_string, "%d.%m").date()
        except:
            print("Format incorect!")
            return
        
        self._set_date = data
        
    def _print_next_3(self):
        days = self._service.get_next_n_days(datetime.today(), 3)
        for i in range(len(days)):
            print(f"Peste {i+1} zile: ")
            for sedinta in days[i]:
                print(sedinta)
            print("------------")
    
    def _export_sedinte(self):
        file_path = input("filepath: ")
        filtru = input("filter: ")
        try:
            count = self._service.export(file_path, filtru)
            print(f"S-au exportat {count} sedinte!")
        except ExportError as err:
            print(err)
    
    def _display_menu(self):
        print("===================================")
        print("1. Adauga sedinte")
        print("2. Seteaza data")
        print("3. Export")
        
    def _adauga_sedinte(self):
        data_string = input("Data (dd.MM): ")
        ora_string = input("Ora (dd:MM): ")
        subiect = input("Subiectul: ")
        extraordinara = input("Extraordinara? [n/y]: ").strip().lower()
        
        try:
            self._service.add_sedinta(data_string,ora_string,subiect,extraordinara)
        except ValidationError as err:
            for eroare in err.get_all():
                print(eroare)
            return
        except RepositoryError as err:
            for eroare in err.get_all():
                print(eroare)
            return
            
        print("Sedinta a fost adaugata!")
    
    def run(self):
        self._print_tomorow()
        
        
        while True:
            if self._set_date != None:
                self._print_next_3()
            
            
            self._display_menu()
            
            command = input("Optiune meniu> ")
            command = command.strip()
            
            match command:
                case "1":
                    self._adauga_sedinte()
                case "2":
                    self._seteaza_data()
                case "3":
                    self._export_sedinte()
                case _:
                    print("This option is not available!")
                    
                    