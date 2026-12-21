class Employe:
    def __init__(self, nom, salaire_base):
        self.nom = nom
        self.salaire_base = salaire_base

    def salaire_total(self):
        return self.salaire_base

    def titre(self):
        return "Employé"

    def __str__(self):
        return f"{self.titre()} {self.nom} gagne {self.salaire_total():.2f} €"


class Commercial(Employe):
    """Salaire de base + commission en pourcentage sur les ventes."""

    def __init__(self, nom, salaire_base, ventes, taux_commission=0.05):
        super().__init__(nom, salaire_base)
        self.ventes = ventes
        self.taux_commission = taux_commission

    def salaire_total(self):
        return self.salaire_base + self.ventes * self.taux_commission

    def titre(self):
        return "Commercial"


class Designer(Employe):
    """Salaire de base + indemnité selon l'outil maîtrisé."""

    INDEMNITES = {"Figma": 400, "Photoshop": 350}

    def __init__(self, nom, salaire_base, outil):
        super().__init__(nom, salaire_base)
        self.outil = outil

    def salaire_total(self):
        return self.salaire_base + self.INDEMNITES.get(self.outil, 200)

    def titre(self):
        return "Designer"


class Stagiaire(Employe):
    """Pas de bonus : le salaire est une fraction du salaire de base."""

    def __init__(self, nom, salaire_base, pourcentage=0.6):
        super().__init__(nom, salaire_base)
        self.pourcentage = pourcentage

    def salaire_total(self):
        return self.salaire_base * self.pourcentage

    def titre(self):
        return "Stagiaire"


if __name__ == "__main__":
    equipe = [
        Employe("Alice", 2000),
        Commercial("Bob", 1800, ventes=20000),
        Designer("Charlie", 2200, "Figma"),
        Stagiaire("Dina", 2000),
    ]

    for personne in equipe:
        print(personne)

    print(f"Masse salariale : {sum(p.salaire_total() for p in equipe):.2f} €")