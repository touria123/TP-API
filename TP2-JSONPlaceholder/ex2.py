"""Exercice 2 : Paramètres de requête et filtrage."""
import time
from collections import defaultdict

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# Q1 : vérifier l'URL réellement construite
reponse = requests.get(f"{BASE_URL}/todos", params={"userId": 3, "completed": "true"})
print("URL appelée :", reponse.url)

# Q2 : tâches de l'utilisateur n°5
todos_5 = requests.get(f"{BASE_URL}/todos", params={"userId": 5}).json()
terminees = sum(1 for t in todos_5 if t["completed"])
print(f"\nUtilisateur 5 : {terminees} terminées, {len(todos_5) - terminees} non terminées")


# Q3 a) : une requête filtrée par utilisateur (10 appels)
def pourcentages_par_requetes():
    resultats = {}
    for user_id in range(1, 11):
        todos = requests.get(f"{BASE_URL}/todos", params={"userId": user_id}).json()
        faites = sum(t["completed"] for t in todos)
        resultats[user_id] = 100 * faites / len(todos)
    return resultats


# Q3 b) : une seule requête puis regroupement en Python
def pourcentages_une_requete():
    todos = requests.get(f"{BASE_URL}/todos").json()
    total = defaultdict(int)
    faites = defaultdict(int)
    for t in todos:
        total[t["userId"]] += 1
        faites[t["userId"]] += t["completed"]
    return {uid: 100 * faites[uid] / total[uid] for uid in sorted(total)}


debut = time.perf_counter()
res_a = pourcentages_par_requetes()
duree_a = time.perf_counter() - debut

debut = time.perf_counter()
res_b = pourcentages_une_requete()
duree_b = time.perf_counter() - debut

print("\nPourcentage de tâches terminées :")
for uid in res_b:
    print(f"  Utilisateur {uid:2} : {res_b[uid]:5.1f} %")
print("Résultats identiques :", res_a == res_b)
print(f"\nMéthode a) 10 requêtes : {duree_a:.3f} s")
print(f"Méthode b) 1 requête   : {duree_b:.3f} s")
# Explication : chaque requête HTTP coûte un aller-retour réseau (latence, connexion),
# qui est bien plus long que le traitement en Python. La méthode a) paie cette latence
# 10 fois alors que la méthode b) ne la paie qu'une fois, le regroupement local étant quasi instantané.

# Q4 : articles 11 à 20 (page 2, 10 par page)
reponse = requests.get(f"{BASE_URL}/posts", params={"_limit": 10, "_page": 2})
print("\nURL :", reponse.url)
for post in reponse.json():
    print(f"[{post['id']}] {post['title']}")
