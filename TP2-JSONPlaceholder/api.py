"""Module d'accès à l'API JSONPlaceholder (exercice 6).

Regroupe les fonctions d'appel avec timeout, gestion des erreurs
et nouvelles tentatives (repris de l'exercice 5).
"""
import time

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 2

# Compteur du nombre de requêtes HTTP réellement envoyées
nb_requetes = 0


class ErreurAPI(Exception):
    """Levée quand l'API ne peut pas fournir la ressource demandée."""


def appel_api(route, params=None, tentatives=3):
    """Effectue un GET sur BASE_URL + route et renvoie les données JSON.

    Réessaie en cas d'erreur réseau, de timeout ou de code 5xx,
    avec une attente croissante (1 s, 2 s, ...). Ne réessaie pas sur un 4xx.
    Lève ErreurAPI en cas d'échec définitif.
    """
    global nb_requetes
    url = f"{BASE_URL}{route}"
    derniere_erreur = None

    for essai in range(tentatives):
        try:
            nb_requetes += 1
            reponse = requests.get(url, params=params, timeout=TIMEOUT)
            if reponse.status_code < 500:
                reponse.raise_for_status()  # 4xx -> HTTPError, pas de nouvel essai
                return reponse.json()
            derniere_erreur = f"erreur serveur {reponse.status_code}"
        except requests.exceptions.HTTPError as e:
            raise ErreurAPI(f"ressource introuvable ({e})") from e
        except requests.exceptions.Timeout:
            derniere_erreur = "délai dépassé"
        except requests.exceptions.ConnectionError:
            derniere_erreur = "serveur injoignable"

        if essai < tentatives - 1:
            time.sleep(2 ** essai)  # 1 s, 2 s, 4 s...

    raise ErreurAPI(f"{url} : {derniere_erreur} après {tentatives} tentatives")


def get_users():
    return appel_api("/users")


def get_posts():
    return appel_api("/posts")


def get_comments():
    return appel_api("/comments")


def get_todos():
    return appel_api("/todos")


def get_albums():
    return appel_api("/albums")
