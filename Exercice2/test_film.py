import pytest
import json
from film import Film, ListeFilms, comparer_films_par_note


class TestFilm:
    def test_creation_valide(self):
        film = Film("Le Parrain", "Francis Ford Coppola", 1972, 9.2)
        assert film.titre == "Le Parrain"
        assert film.realisateur == "Francis Ford Coppola"
        assert film.annee == 1972
        assert film.note == 9.2

    def test_immuabilite(self):
        film = Film("Inception", "Christopher Nolan", 2010, 8.8)
        with pytest.raises(Exception):
            film.titre = "Nouveau titre"

    def test_to_json(self):
        film = Film("Pulp Fiction", "Quentin Tarantino", 1994, 8.9)
        json_str = film.to_json()
        data = json.loads(json_str)
        assert data["titre"] == "Pulp Fiction"
        assert data["realisateur"] == "Quentin Tarantino"
        assert data["annee"] == 1994
        assert data["note"] == 8.9

    def test_est_classique_vrai(self):
        film = Film("Les Affranchis", "Martin Scorsese", 1990, 8.7)
        assert film.est_classique() is True

    def test_est_classique_faux(self):
        film = Film("Dunkerque", "Christopher Nolan", 2017, 7.9)
        assert film.est_classique() is False

    def test_from_json_valide(self):
        json_str = '{"titre": "Matrix", "realisateur": "Les Wachowski", "annee": 1999, "note": 8.7}'
        film = Film.from_json(json_str)
        assert film.titre == "Matrix"
        assert film.realisateur == "Les Wachowski"
        assert film.annee == 1999
        assert film.note == 8.7

    def test_from_json_invalide(self):
        json_str = '{"titre": "Film"}'
        with pytest.raises(ValueError, match="Champs manquants"):
            Film.from_json(json_str)

    def test_validation_note_trop_basse(self):
        with pytest.raises(ValueError, match="La note doit être entre"):
            Film("Titre", "Réalisateur", 2020, -1.0)

    def test_validation_note_trop_haute(self):
        with pytest.raises(ValueError, match="La note doit être entre"):
            Film("Titre", "Réalisateur", 2020, 11.0)

    def test_validation_annee_negative(self):
        with pytest.raises(ValueError, match="L'année doit être positive"):
            Film("Titre", "Réalisateur", -2020, 5.0)

    def test_validation_annee_zero(self):
        with pytest.raises(ValueError, match="L'année doit être positive"):
            Film("Titre", "Réalisateur", 0, 5.0)

    def test_comparaison_egalite(self):
        film1 = Film("Titanic", "James Cameron", 1997, 7.8)
        film2 = Film("Titanic", "James Cameron", 1997, 7.8)
        film3 = Film("Titanic", "James Cameron", 1997, 8.5)
        assert film1 == film2
        assert film1 == film3

    def test_repr(self):
        film = Film("Avatar", "James Cameron", 2009, 7.8)
        repr_str = repr(film)
        assert "Film" in repr_str
        assert "Avatar" in repr_str


class TestListeFilms:
    def test_creation_liste_vide(self):
        liste = ListeFilms()
        assert len(liste) == 0

    def test_ajouter_film(self):
        liste = ListeFilms()
        film = Film("Interstellar", "Christopher Nolan", 2014, 8.6)
        liste.ajouter(film)
        assert len(liste) == 1
        assert liste[0] == film

    def test_supprimer_film_existant(self):
        film1 = Film("Film1", "Réalisateur1", 2000, 7.0)
        film2 = Film("Film2", "Réalisateur2", 2001, 8.0)
        liste = ListeFilms([film1, film2])
        resultat = liste.supprimer("Film1")
        assert resultat is True
        assert len(liste) == 1
        assert liste[0] == film2

    def test_supprimer_film_inexistant(self):
        film = Film("Film1", "Réalisateur1", 2000, 7.0)
        liste = ListeFilms([film])
        resultat = liste.supprimer("FilmInexistant")
        assert resultat is False
        assert len(liste) == 1

    def test_trier_par_note(self):
        film1 = Film("Film1", "Réalisateur1", 2000, 9.0)
        film2 = Film("Film2", "Réalisateur2", 2001, 7.0)
        film3 = Film("Film3", "Réalisateur3", 2002, 8.0)
        liste = ListeFilms([film1, film2, film3])
        films_tries = liste.trier_par_note()
        assert films_tries[0] == film2
        assert films_tries[1] == film3
        assert films_tries[2] == film1

    def test_films_classiques(self):
        film1 = Film("Classique1", "Réalisateur1", 1990, 8.0)
        film2 = Film("Moderne1", "Réalisateur2", 2010, 7.0)
        film3 = Film("Classique2", "Réalisateur3", 1985, 9.0)
        liste = ListeFilms([film1, film2, film3])
        classiques = liste.films_classiques()
        assert len(classiques) == 2
        assert film1 in classiques
        assert film3 in classiques
        assert film2 not in classiques

    def test_to_json_liste(self):
        film1 = Film("Film1", "Réalisateur1", 2000, 7.0)
        film2 = Film("Film2", "Réalisateur2", 2001, 8.0)
        liste = ListeFilms([film1, film2])
        json_str = liste.to_json()
        data = json.loads(json_str)
        assert len(data) == 2
        assert data[0]["titre"] == "Film1"
        assert data[1]["titre"] == "Film2"

    def test_from_json_liste(self):
        json_str = '''
        [
            {"titre": "Film1", "realisateur": "Réalisateur1", "annee": 2000, "note": 7.0},
            {"titre": "Film2", "realisateur": "Réalisateur2", "annee": 2001, "note": 8.0}
        ]
        '''
        liste = ListeFilms.from_json(json_str)
        assert len(liste) == 2
        assert liste[0].titre == "Film1"
        assert liste[1].titre == "Film2"

    def test_iteration(self):
        films = [
            Film("Film1", "Réalisateur1", 2000, 7.0),
            Film("Film2", "Réalisateur2", 2001, 8.0)
        ]
        liste = ListeFilms(films)
        films_iteres = [film for film in liste]
        assert films_iteres == films


class TestFonctionsUtilitaires:
    def test_comparer_films_par_note(self):
        film_faible = Film("Film1", "Réalisateur1", 2000, 5.0)
        film_moyen = Film("Film2", "Réalisateur2", 2001, 7.0)
        film_eleve = Film("Film3", "Réalisateur3", 2002, 9.0)
        assert comparer_films_par_note(film_faible, film_moyen) == -1
        assert comparer_films_par_note(film_moyen, film_faible) == 1
        assert comparer_films_par_note(film_moyen, film_eleve) == -1
        assert comparer_films_par_note(film_eleve, film_moyen) == 1
        assert comparer_films_par_note(film_moyen, film_moyen) == 0


def test_cas_limites():
    film = Film("Film", "Réalisateur", 2020, 0.0)
    assert film.note == 0.0
    film = Film("Film", "Réalisateur", 2020, 10.0)
    assert film.note == 10.0
    film = Film("Film: Le Retour", "Réalisateur O'Conner", 2020, 7.5)
    json_str = film.to_json()
    assert "Film: Le Retour" in json_str


if __name__ == "__main__":
    pytest.main([__file__, "-v"])