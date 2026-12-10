"""Exercice 4 (Q4) : petit client en ligne de commande pour les articles.

Utilisation :
    python blog.py lire 5
    python blog.py creer "Titre" "Contenu"
    python blog.py modifier 5 "Nouveau titre"
    python blog.py supprimer 5
"""
import sys

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
HEADERS = {"Content-Type": "application/json; charset=UTF-8"}


def lire(post_id):
    return requests.get(f"{BASE_URL}/posts/{post_id}")


def creer(titre, contenu):
    data = {"title": titre, "body": contenu, "userId": 1}
    return requests.post(f"{BASE_URL}/posts", json=data, headers=HEADERS)


def modifier(post_id, titre):
    return requests.patch(f"{BASE_URL}/posts/{post_id}", json={"title": titre}, headers=HEADERS)


def supprimer(post_id):
    return requests.delete(f"{BASE_URL}/posts/{post_id}")


COMMANDES = {
    "lire": (lire, 1),
    "creer": (creer, 2),
    "modifier": (modifier, 2),
    "supprimer": (supprimer, 1),
}


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDES:
        print(__doc__)
        sys.exit(1)

    fonction, nb_args = COMMANDES[sys.argv[1]]
    args = sys.argv[2:]
    if len(args) != nb_args:
        print(f"La commande '{sys.argv[1]}' attend {nb_args} argument(s).")
        sys.exit(1)

    reponse = fonction(*args)
    print("Code :", reponse.status_code)
    print(reponse.json())
    if reponse.request.body is not None:
        print("Content-Type envoyé :", reponse.request.headers.get("Content-Type"))


if __name__ == "__main__":
    main()
