
# ue19-lab-05 – Générateur de blagues

programme Python qui interroge l'API publique [JokeAPI](https://v2.jokeapi.dev/) et affiche une blague en français.

## Fonctionnalités
- appelle l'API JokeAPI avec la librairie `requests`
- affiche une blague
- si la blague est en deux parties il affiche question puis reponse
- mode "safe" activé pour eviter des blagues offensante
- affiche un message clair si l'API ne répond pas

## Prérequis
- Python 3 ou docker 

## Installation et lancement avec Python
```bash
git clone https://github.com/salmitx/ue19-lab-05.git
cd ue19-lab-05
pip install -r requirements.txt
python app.py
```

## Lancement avec Docker
```bash
docker build -t ue19-lab-05 .
docker run --rm ue19-lab-05
```

## Lancer avec l'image de GitHub Packages
```bash
docker run --rm ghcr.io/salmitx/ue19-lab-05:main
```

## Fichiers du projet 
| Fichier | Rôle |
|---|---|
| `app.py` | le programme qui interroge l'API |
| `requirements.txt` | les dépendances Python |
| `Dockerfile` | la recette pour construire l'image du conteneur |
| `.github/workflows/docker.yml` | la GitHub Action qui construit, scanne et publie l'image |

Chaque lancement affiche une nouvelle blague.

## Crédits
- Les blagues viennent de JokeAPI : https://v2.jokeapi.dev/
- Projet réalisé par Salma dans le cadre du cours UE19 Sécurité opérationnelle à HELMo.

## Licence
Projet libre d'utilisation à but éducatif.

## Exemple
Quand on lance le programme on obtient par exemple :

Pourquoi les plongeurs plongent-ils toujours en arrière ?
... Parce que sinon ils tombent dans le bateau.
