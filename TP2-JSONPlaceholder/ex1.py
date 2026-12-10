"""Exercice 1 : Première requête GET."""
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def get_user(user_id):
    """Renvoie le dictionnaire d'un utilisateur."""
    reponse = requests.get(f"{BASE_URL}/users/{user_id}")
    return reponse.json()


if __name__ == "__main__":
    # Q1 : première requête et type renvoyé par .json()
    reponse = requests.get(f"{BASE_URL}/users/1")
    print(reponse.status_code)
    print(reponse.json())
    print("Type renvoyé par reponse.json() :", type(reponse.json()))  # <class 'dict'>

    # Q2 : nom, e-mail et ville de l'utilisateur n°1
    user = reponse.json()
    print("\nNom   :", user["name"])
    print("Email :", user["email"])
    print("Ville :", user["address"]["city"])  # la ville est dans un sous-dictionnaire

    # Q3 : fonction get_user
    print("\nget_user(2) ->", get_user(2)["name"])

    # Q4 : liste complète des utilisateurs ([id] Nom – entreprise)
    print()
    utilisateurs = requests.get(f"{BASE_URL}/users").json()  # ici une list de dict
    for u in utilisateurs:
        print(f"[{u['id']}] {u['name']} – {u['company']['name']}")
