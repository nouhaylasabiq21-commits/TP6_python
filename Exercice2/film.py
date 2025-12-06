from dataclasses import dataclass, asdict, field
import json
from typing import Self


@dataclass(frozen=True, slots=True, order=False)
class Film:
    titre: str
    realisateur: str
    annee: int
    note: float = field(compare=False)

    def __post_init__(self):
        if self.annee <= 0:
            raise ValueError(f"L'année doit être positive : {self.annee}")
        if not (0.0 <= self.note <= 10.0):
            raise ValueError(f"La note doit être entre 0 et 10 : {self.note}")

    def to_json(self) -> str:
        return json.dumps(asdict(self), ensure_ascii=False, indent=2)

    def est_classique(self) -> bool:
        return self.annee < 2000

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        try:
            data = json.loads(json_str)
        except json.JSONDecodeError as e:
            raise ValueError(f"JSON invalide : {e}")

        champs_requis = {"titre", "realisateur", "annee", "note"}
        champs_presents = set(data.keys())
        champs_manquants = champs_requis - champs_presents

        if champs_manquants:
            raise ValueError(f"Champs manquants : {', '.join(champs_manquants)}")

        return cls(**data)

    @classmethod
    def from_dict(cls, data: dict) -> Self:
        return cls(**data)


class ListeFilms:
    def __init__(self, films: list[Film] = None):
        self._films = films if films is not None else []

    def ajouter(self, film: Film) -> None:
        self._films.append(film)

    def supprimer(self, titre: str) -> bool:
        for i, film in enumerate(self._films):
            if film.titre == titre:
                del self._films[i]
                return True
        return False

    def trier_par_note(self) -> list[Film]:
        return sorted(self._films, key=lambda f: f.note)

    def trier_par_annee(self) -> list[Film]:
        return sorted(self._films, key=lambda f: f.annee)

    def films_classiques(self) -> list[Film]:
        return [film for film in self._films if film.est_classique()]

    def to_json(self) -> str:
        films_data = [asdict(film) for film in self._films]
        return json.dumps(films_data, ensure_ascii=False, indent=2)

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        try:
            films_data = json.loads(json_str)
        except json.JSONDecodeError as e:
            raise ValueError(f"JSON invalide : {e}")

        films = []
        for data in films_data:
            champs_requis = {"titre", "realisateur", "annee", "note"}
            champs_manquants = champs_requis - set(data.keys())
            if champs_manquants:
                raise ValueError(f"Champs manquants : {', '.join(champs_manquants)}")
            films.append(Film.from_dict(data))

        return cls(films)

    def __len__(self) -> int:
        return len(self._films)

    def __getitem__(self, index: int) -> Film:
        return self._films[index]

    def __iter__(self):
        return iter(self._films)

    def __repr__(self) -> str:
        return f"ListeFilms({len(self)} films)"


def comparer_films_par_note(film1: Film, film2: Film) -> int:
    if film1.note < film2.note:
        return -1
    elif film1.note > film2.note:
        return 1
    return 0