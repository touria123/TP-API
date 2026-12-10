# TP 2 - API JSONPlaceholder avec Python

API utilisée : https://jsonplaceholder.typicode.com
Bibliothèque : `requests` (`pip install requests`)

| Fichier | Contenu |
|---|---|
| `ex1.py` | Première requête GET |
| `ex2.py` | Paramètres de requête et filtrage |
| `ex3.py` | Combiner plusieurs ressources |
| `ex4.py` | POST, PUT, PATCH, DELETE |
| `blog.py` | Client en ligne de commande (exercice 4) |
| `ex5.py` | Gestion des erreurs |
| `api.py` | Fonctions d'appel à l'API (exercice 6) |
| `rapport.py` | Rapport d'activité (exercice 6), `ex6.py` le lance |

## Exercice 1
- `reponse.json()` renvoie un **dictionnaire** (`dict`) pour `/users/1` et une **liste de dictionnaires** pour `/users`.
- La ville se trouve dans un sous-dictionnaire : `user["address"]["city"]`.

## Exercice 2
- URL construite : `https://jsonplaceholder.typicode.com/todos?userId=3&completed=true`
- Utilisateur 5 : 12 tâches terminées, 8 non terminées.
- Temps mesurés : méthode a) (10 requêtes) ≈ 10,8 s ; méthode b) (1 requête) ≈ 1,1 s.
- **Explication :** chaque requête HTTP coûte un aller-retour réseau, beaucoup plus long que le traitement en Python. La méthode a) paie cette latence 10 fois, la méthode b) une seule fois, et le regroupement local est quasi instantané.

## Exercice 3
- La version finale envoie **3 requêtes HTTP** : `/users`, `/posts`, `/comments`.
- Tous les utilisateurs ont 10 articles de 5 commentaires, soit 50 commentaires chacun : ils sont à égalité.

## Exercice 4
- `POST` renvoie **201 Created** (id attribué : 101). Le code 201 indique qu'une nouvelle ressource a été créée, alors que 200 signifie seulement « succès ».
- `PUT` avec seulement le titre renvoie `{'title': ..., 'id': 1}` : **`body` et `userId` disparaissent**, car PUT remplace toute la ressource. `PATCH` ne modifie que le titre et garde les autres champs.
- `DELETE` renvoie **200** avec un corps vide `{}`.
- L'en-tête `Content-Type: application/json; charset=UTF-8` est bien présent dans `reponse.request.headers`.

```
python blog.py lire 5
python blog.py creer "Titre" "Contenu"
python blog.py modifier 5 "Nouveau titre"
python blog.py supprimer 5
```

## Exercice 5
`/users/999` renvoie **404** et `reponse.json()` renvoie `{}` (dictionnaire vide).

| Situation | Exception ou code | Réaction du script |
|---|---|---|
| Ressource introuvable | Code 404, `requests.exceptions.HTTPError` (via `raise_for_status()`) | Message clair, renvoie `None`, **pas de nouvel essai** |
| Serveur injoignable | `requests.exceptions.ConnectionError` | Nouvel essai après 1 s, 2 s, 4 s, puis abandon et `None` |
| Réponse trop lente | `requests.exceptions.Timeout` (`timeout=2`) | Nouvel essai avec attente croissante, puis abandon |
| Erreur serveur | Code 5xx (500, 503…) | Nouvel essai avec attente croissante, puis abandon |

## Exercice 6 - Rapport d'activité
```
python rapport.py                  # génère rapport.csv et rapport.json
python rapport.py --user 3         # rapport d'un seul utilisateur
python rapport.py --format csv     # un seul format (csv ou json)
```
- `api.py` regroupe les appels (timeout de 2 s, nouvelles tentatives, exception `ErreurAPI`) ; `rapport.py` l'importe.
- **5 requêtes HTTP** au total, une par route : `/users`, `/posts`, `/comments`, `/todos`, `/albums`.
- Aucun identifiant ni nombre d'utilisateurs n'est écrit en dur : tout est déduit de `/users`.
- Si l'API est injoignable, le script affiche un message et s'arrête avec le code 1.
- Utilisateur le plus actif : score = articles + commentaires reçus + tâches + albums. Dans JSONPlaceholder, tous les utilisateurs ont le même score (90), donc le script affiche l'égalité.
- Taux moyen de tâches terminées : 45,0 %.
