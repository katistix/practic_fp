from repos.SedinteRepo import SedinteRepo
from services.SedinteService import SedinteService
from ui.consola import Consola

if __name__ == '__main__':
    repo = SedinteRepo("data/database.csv")
    service = SedinteService(repo)
    ui = Consola(service)
    
    ui.run()