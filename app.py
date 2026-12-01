"""Petit programme qui affiche une blague en français grâce à JokeAPI."""

import requests

URL = "https://v2.jokeapi.dev/joke/Any"
PARAMS = {"lang": "fr", "safe-mode": ""}


def recuperer_blague():
    """renvoie texte de la blaque."""
    reponse = requests.get(URL, params=PARAMS, timeout=10)
    reponse.raise_for_status()
    data = reponse.json()

    if data.get("error"):
        raise RuntimeError(data.get("message", "erreur de l'API"))
#renvoie une blague 
    
    if data["type"] == "single":
        return data["joke"]
    return f"{data['setup']}\n... {data['delivery']}"


def main():
    try:
        print(recuperer_blague())
    except (requests.RequestException, RuntimeError) as erreur:
        print(f"Impossible de récupérer une blague : {erreur}")


if __name__ == "__main__":
    main()
