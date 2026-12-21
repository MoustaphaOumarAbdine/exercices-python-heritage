class Document:
    def __init__(self, titre, annee):
        self.titre = titre
        self.annee = annee

    def type_document(self):
        return "Document"

    def details(self):
        return ""

    def __str__(self):
        return f"{self.type_document()} : {self.titre}{self.details()} [{self.annee}]"

    def afficher(self):
        print(self)

    def age(self, annee_courante=2026):
        return annee_courante - self.annee


class Livre(Document):
    def __init__(self, titre, annee, auteur):
        super().__init__(titre, annee)
        self.auteur = auteur

    def type_document(self):
        return "Livre"

    def details(self):
        return f", écrit par {self.auteur}"


class Magazine(Document):
    def __init__(self, titre, annee, numero):
        super().__init__(titre, annee)
        self.numero = numero

    def type_document(self):
        return "Magazine"

    def details(self):
        return f", numéro {self.numero}"


class DVD(Document):
    def __init__(self, titre, annee, duree_minutes):
        super().__init__(titre, annee)
        self.duree_minutes = duree_minutes

    def type_document(self):
        return "DVD"

    def details(self):
        heures, minutes = divmod(self.duree_minutes, 60)
        return f", durée {heures}h{minutes:02d}"


if __name__ == "__main__":
    docs = [
        Livre("1984", 1949, "George Orwell"),
        Magazine("Science & Vie", 2023, 456),
        Livre("Le Petit Prince", 1943, "Antoine de Saint-Exupéry"),
        DVD("Inception", 2010, 148),
    ]

    for d in docs:
        d.afficher()

    plus_ancien = min(docs, key=lambda d: d.annee)
    print(f"Le plus ancien : {plus_ancien.titre} ({plus_ancien.age()} ans)")