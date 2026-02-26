class personnage:
    def __init__(self, pv, dégat, nom, endurence, point_bouclier):
        self.pv = pv
        self.dégat = dégat
        self.nom = nom
        self.endurence = endurence
        self.point_bouclier = point_bouclier

    def dégats(self):
        print(f"{self.nom} fais {self.dégat} point de dégat.")

    def stats(self):
        print(f"{self.nom} a {self.pv} point de vie avec {self.point_bouclier} point de bouclier et {self.endurence} d'endurences.")

mon_personnage = personnage(10, 5, "John", 2, 3)
mon_personnage.stats()

mon_ennemi = personnage(6, 2, "Gobelin", 1, 4)
mon_ennemi.dégats()
mon_ennemi.stats()