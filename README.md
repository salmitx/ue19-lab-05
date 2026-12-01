
# ue19-lab-05 – Générateur de blagues

Petit programme Python qui interroge l'API publique [JokeAPI](https://v2.jokeapi.dev/) et affiche une blague en français.

## Fonctionnalités
- appelle l'API JokeAPI avec la librairie `requests`
- affiche une blague (en une ou deux parties : question puis chute)
- mode "safe" activé pour éviter les blagues offensantes
- affiche un message clair si l'API ne répond pas

## Prérequis
- Python 3.10 ou plus récent, **ou** Docker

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

## Lancement depuis l'image publiée sur GitHub Packages
```bash
docker run --rm ghcr.io/salmitx/ue19-lab-05:main
```

## Fichiers
| Fichier | Rôle |
|---|---|
| `app.py` | le programme qui interroge l'API |
| `requirements.txt` | les dépendances Python |
| `Dockerfile` | la recette pour construire l'image du conteneur |
| `.github/workflows/docker.yml` | la GitHub Action qui construit, scanne et publie l'image |
