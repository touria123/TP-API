"""Exercice 5 : Gérer les erreurs."""
import time

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 2  # délai maximal (en secondes) pour toutes les requêtes


# Q1 : ressource inexistante
reponse = requests.get(f"{BASE_URL}/users/999", timeout=TIMEOUT)
print("Code /users/999 :", reponse.status_code)  # 404
print("Contenu json()  :", reponse.json())       # {} (dictionnaire vide)


# Q2 : get_user robuste
def get_user(user_id):
    """Renvoie le dictionnaire de l'utilisateur, ou None en cas de problème."""
    try:
        reponse = requests.get(f"{BASE_URL}/users/{user_id}", timeout=TIMEOUT)
        reponse.raise_for_status()  # lève HTTPError si le code est 4xx ou 5xx
        return reponse.json()
    except requests.exceptions.HTTPError:
        print(f"Utilisateur {user_id} introuvable (code {reponse.status_code}).")
    except requests.exceptions.Timeout:
        print("Le serveur met trop de temps à répondre.")
    except requests.exceptions.ConnectionError:
        print("Impossible de joindre le serveur.")
    return None


print("\nget_user(1)   ->", get_user(1)["name"])
print("get_user(999) ->", get_user(999))

# Q3 : panne réseau simulée
print()
try:
    requests.get("https://jsonplaceholder.invalid", timeout=TIMEOUT)
except requests.exceptions.ConnectionError:
    print("ConnectionError : serveur injoignable.")

# Q4 : délai trop court (0.001 s) pour provoquer un Timeout
try:
    requests.get(f"{BASE_URL}/users", timeout=0.001)
except requests.exceptions.Timeout:
    print("Timeout : la réponse a mis trop de temps.")


# Q5 : appels avec nouvelles tentatives
def appel_api(url, tentatives=3):
    """Effectue un GET et réessaie en cas d'erreur réseau ou de code 5xx.

    Attente croissante entre les essais : 1 s, 2 s, 4 s...
    Pas de nouvel essai sur une erreur 4xx (ex. 404) : la réessayer ne changerait rien.
    Renvoie les données JSON, ou None en cas d'échec.
    """
    for essai in range(tentatives):
        try:
            reponse = requests.get(url, timeout=TIMEOUT)
            if reponse.status_code < 500:
                reponse.raise_for_status()  # 4xx -> HTTPError, pas de nouvel essai
                return reponse.json()
            print(f"Essai {essai + 1} : erreur serveur {reponse.status_code}")
        except requests.exceptions.HTTPError as e:
            print(f"Erreur client, abandon : {e}")
            return None
        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout) as e:
            print(f"Essai {essai + 1} : erreur réseau ({type(e).__name__})")

        if essai < tentatives - 1:
            attente = 2 ** essai  # 1, 2, 4 secondes
            print(f"  nouvel essai dans {attente} s...")
            time.sleep(attente)

    print("Échec après", tentatives, "tentatives.")
    return None


print("\n-- appel_api sur une URL valide --")
print(appel_api(f"{BASE_URL}/users/1")["name"])
print("\n-- appel_api sur un 404 (pas de nouvel essai) --")
appel_api(f"{BASE_URL}/users/999")
print("\n-- appel_api sur un serveur injoignable --")
appel_api("https://jsonplaceholder.invalid")
