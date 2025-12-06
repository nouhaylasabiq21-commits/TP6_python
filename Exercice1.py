from dataclasses import dataclass, asdict, field
import json
from typing import Self


@dataclass(frozen=True, slots=True, order=False)
class Livre:
    titre: str
    auteur: str
    annee: int
    prix: float = field(compare=False) 

    def to_json(self) -> str:
        return json.dumps(asdict(self), ensure_ascii=False)

    def promo(self, prix_reduit: float) -> Self:
        
        if prix_reduit < 0:
            raise ValueError("Le prix reduit doit etre positif")
        return Livre(
            titre=self.titre,
            auteur=self.auteur,
            annee=self.annee,
            prix=prix_reduit
        )

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        data = json.loads(json_str)
        return cls(**data)

    @classmethod
    def from_dict(cls, data: dict) -> Self:
        return cls(**data)



def charger_livres_json(json_str: str) -> list[Livre]:
    
    data = json.loads(json_str)
    return [Livre.from_dict(livre_data) for livre_data in data]


def trier_par_prix(livres: list[Livre]) -> list[Livre]:
    
    return sorted(livres, key=lambda livre: livre.prix)

if __name__ == "__main__":
    livre1 = Livre("1984", "George Orwell", 1949, 9.90)
    print("Livre original :")
    print(livre1.to_json())
    
    livre_promo = livre1.promo(7.90)
    print("\nLivre avec promotion :")
    print(livre_promo.to_json())
    
    json_str = '{"titre": "Le Petit Prince", "auteur": "Antoine de Saint-Exupéry", "annee": 1943, "prix": 8.50}'
    livre2 = Livre.from_json(json_str)
    print("\nLivre charge depuis JSON :")
    print(livre2)
    
    livre3 = Livre("Fahrenheit 451", "Ray Bradbury", 1953, 10.50)
    
    print(f"\nComparaison par titre/auteur/annee :")
    print(f"livre1 == livre_promo ? {livre1 == livre_promo}")  
    print(f"livre1 == livre1 ? {livre1 == livre1}")
    
    livres = [livre1, livre2, livre3, livre_promo]
    livres_tries = trier_par_prix(livres)
    print("\nLivres triés par prix croissant :")
    for livre in livres_tries:
        print(f"  {livre.titre}: {livre.prix} DH")
    
    liste_json = json.dumps([
        {"titre": "Dune", "auteur": "Frank Herbert", "annee": 1965, "prix": 12.90},
        {"titre": "Fondation", "auteur": "Isaac Asimov", "annee": 1951, "prix": 11.50}
    ])
    liste_livres = charger_livres_json(liste_json)
    print("\nLivres charges depuis liste JSON :")
    for livre in liste_livres:
        print(f"  {livre.titre} ({livre.annee})")