# Création d'un premier scénario de test et apprendre à le lire avec python

# Liaison des scénarios entre JSON et Python

# --- Les imports : on charge les outils dont le programme a besoin ---
import json                     # Permet de lire et d'écrire des fichiers JSON
import anthropic                # La bibliothèque officielle pour parler à Claude
import os                       # Donne accès au système, ici pour lire les variables d'environnement
from dotenv import load_dotenv  # Sert à lire le fichier .env où est rangée la clé API
import time                     # Permet de faire des pauses dans le programme


# On lit le fichier .env : son contenu devient disponible comme variables d'environnement
load_dotenv()

# On récupère la clé API rangée dans le .env sous le nom ANTHROPIC_API_KEY
api_key = os.getenv("ANTHROPIC_API_KEY")


# --- Lecture du fichier JSON ---
# On ouvre scenarios.json en lecture ('r' = read).
# encoding='utf-8' répond à ta question : c'est ce qui permet de lire correctement
# les accents (é, è, à…). Sans ça, Windows pourrait afficher des caractères bizarres.
# Le "with" ferme automatiquement le fichier une fois qu'on a fini de le lire.
with open(os.path.join(os.path.dirname(__file__), '..', 'scenarios', 'scenarios.json'), 'r', encoding='utf-8') as fichier:
    # json.load transforme le texte JSON en données Python (ici une liste de scénarios)
    donnees = json.load(fichier)

#Afficher les données pour vérifier le contenu
#print(donnees)

# Accéder à une donnée précise pour l'envoyer à LLM

# Récuperer uniquement le scénario

# On donne un nom plus parlant à nos données : c'est la liste de tous les scénarios
scenarios = donnees

# Boucle pour parcourir plusieurs scénarions
# Liaison avec clé API
# On crée le "client", c'est-à-dire l'objet qui va envoyer nos questions à Claude avec notre clé
client = anthropic.Anthropic(api_key=api_key)

# Liste vide dans laquelle on va ranger les réponses de Claude au fur et à mesure
resultats = []

# On passe sur chaque scénario de la liste, un par un
for scenario in scenarios:
    # On récupère le texte du scénario (la valeur associée à la clé "text" dans le JSON)
    texte = scenario["text"]

    # On découpe le texte en mots avec split(), puis on compte combien il y en a avec len()
    nombre_mots = len(texte.split())
    #print(nombre_mots)



    # --- Envoi de la question à Claude ---
    # client.messages.create envoie un message à Claude et attend sa réponse.
    # - model : le modèle de Claude qu'on utilise
    # - max_tokens : la longueur maximale de la réponse (environ 1024 morceaux de mots)
    # - messages : la conversation ; ici un seul message, envoyé par l'utilisateur ("user")
    # Le texte entre triples guillemets est le prompt. Le "f" devant permet d'y insérer
    # le scénario à la place de {texte}. Les doubles accolades {{ }} servent à écrire
    # de vraies accolades dans le texte, sans que Python les prenne pour une variable.
    message = client.messages.create(
        model="claude-sonnet-5-5",
        max_tokens=1024,
        messages=[
            {"role":"user","content": f""""
Analyse les informations suivantes :
{texte}

Détermine si les informations sont :
-contradictoires
-cohérentes
-insuffisantes

Réponds en format JSON comme l'exemple ci-dessous :
{{
"category" : "contradictoires",
"confidence" : 85,
"explanation" : "Ton raisonnement ici"
}}
N'oublie pas pour la confidence de l'indiquer en pourcentage,
Ne mets pas de backticks dans tes réponses
"""}
        ]
    )

    # La réponse de Claude arrive sous forme de liste de blocs : on prend le premier
    # bloc ([0]) et on garde uniquement son texte (.text).
    # Attention : on réutilise le nom "texte", donc l'ancien contenu (le scénario) est remplacé.
    texte = message.content[0].text

    # On ajoute à notre liste un petit dictionnaire : l'identifiant du scénario + la réponse de Claude
    resultats.append({"id": scenario["id"], "response":texte})

    # Pause d'une seconde avant le scénario suivant, pour ne pas envoyer les requêtes trop vite
    time.sleep(1)

    # On affiche la réponse dans le terminal pour la suivre en direct
    print(texte)



# --- Sauvegarde des résultats ---
# On ouvre (ou crée) le fichier résultat.json en écriture ('w' = write),
# puis json.dump y écrit la liste des résultats au format JSON.
# - indent=2 : met le fichier en forme avec des retraits, pour qu'il soit lisible
# - ensure_ascii=False : garde les accents tels quels au lieu de les remplacer par des codes (\u00e9…)
results_path = os.path.join(os.path.dirname(__file__), '..', 'results', 'résultat.json')
donnees_json=json.dump(resultats, open(results_path, 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
