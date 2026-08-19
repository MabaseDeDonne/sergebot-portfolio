"""
=========================================================
SERGEBOT AI
Version : 5.0 — moteur Groq GPT-OSS
Auteur  : K. Dadjo M. Serge

Assistant IA professionnel pour le portfolio SergeBot AI.
Cette version conserve la logique métier existante et
renforce la gestion du moteur Groq.
=========================================================
"""

import os
import re
from typing import List, Dict

from groq import Groq
from dotenv import load_dotenv

from prompts import SYSTEM_PROMPT
from knowledge import (
    PROFILE,
    PROJECTS,
    SKILLS,
    SERVICES
)

# -------------------------------------------------------
# Chargement des variables d'environnement
# -------------------------------------------------------

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise ValueError(
        "La variable GROQ_API_KEY est introuvable. "
        "Vérifiez votre fichier .env et relancez Streamlit."
    )

client = Groq(api_key=API_KEY)

# -------------------------------------------------------
# Modèles Groq
# -------------------------------------------------------
# Le premier est privilégié. Le second sert de secours si
# le premier est indisponible ou non accessible au projet.
# -------------------------------------------------------

PREFERRED_MODELS = [
    "openai/gpt-oss-120b",
    "openai/gpt-oss-20b",
]

TEMPERATURE = 0.85
TOP_P = 0.95
MAX_TOKENS = 700
MEMORY_LIMIT = 10

# -------------------------------------------------------
# Utilitaires Groq
# -------------------------------------------------------

def _is_model_access_error(exc):
    """Retourne True pour une erreur indiquant que le modèle
    demandé n'est pas disponible, pas autorisé ou introuvable."""
    status = getattr(exc, "status_code", None)
    message = str(exc).lower()

    return (
        status == 404
        or "model_not_found" in message
        or "does not exist" in message
        or "not found" in message
        or "not available" in message
        or "not have access" in message
        or "do not have access" in message
    )


def _ask_model(model, messages):
    """Effectue un appel Groq avec un modèle donné."""
    return client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=TEMPERATURE,
        top_p=TOP_P,
        max_completion_tokens=MAX_TOKENS,
    )


# -------------------------------------------------------
# Classe principale
# -------------------------------------------------------

class SergeBot:

    def __init__(self):

        self.profile = PROFILE

        self.projects = PROJECTS

        self.skills = SKILLS

        self.services = SERVICES

    # -----------------------------------------------
    # Détection de la langue
    # -----------------------------------------------

    def detect_language(self, text):

        english_words = [

            "hello",

            "python",

            "developer",

            "project",

            "software",

            "experience",

            "skills",

            "engineer"

        ]

        text = text.lower()

        score = sum(
            word in text
            for word in english_words
        )

        if score >= 2:

            return "en"

        return "fr"

    # -----------------------------------------------
    # Détection du type de visiteur
    # -----------------------------------------------

    def detect_visitor(self, text):

        txt = text.lower()

        recruiter = [

            "emploi",

            "cv",

            "recrut",

            "embauche",

            "linkedin",

            "experience",

            "expérience"

        ]

        client = [

            "prix",

            "budget",

            "devis",

            "entreprise",

            "application",

            "erp",

            "site",

            "logiciel"

        ]

        developer = [

            "python",

            "api",

            "langchain",

            "mysql",

            "php",

            "c++",

            "code",

            "algorithme"

        ]

        if any(word in txt for word in recruiter):

            return "recruteur"

        if any(word in txt for word in client):

            return "client"

        if any(word in txt for word in developer):

            return "developpeur"

        return "visiteur"

    # -----------------------------------------------
    # Nettoyage du texte
    # -----------------------------------------------

    def clean_text(self, text):

        text = text.replace("\n\n\n", "\n\n")

        text = re.sub(r"\s+", " ", text)

        return text.strip()

    # -----------------------------------------------
    # Limitation mémoire
    # -----------------------------------------------

    def reduce_history(self, messages):

        return messages[-MEMORY_LIMIT:]

    # -----------------------------------------------
    # Dernières réponses
    # -----------------------------------------------

    def last_answers(self, messages):

        history = []

        for m in messages:

            if m["role"] == "assistant":

                history.append(m["content"])

        return history[-3:]

# -------------------------------------------------------
# Fonction appelée par Streamlit
# -------------------------------------------------------

def interroger_groq(messages):
    """
    Interface unique entre Streamlit et Groq.

    Essaie les modèles GPT-OSS dans l’ordre défini dans PREFERRED_MODELS.
    Si le premier modèle n'est pas accessible, le second est tenté.
    Les autres erreurs API sont remontées avec un message lisible.
    """

    bot = SergeBot()
    messages = bot.reduce_history(messages)

    payload = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        *messages
    ]

    last_error = None

    for model in PREFERRED_MODELS:
        try:
            response = _ask_model(model, payload)

            if not response.choices:
                raise RuntimeError(
                    f"Groq n'a retourné aucun choix avec le modèle {model}."
                )

            answer = response.choices[0].message.content or ""

            if not answer.strip():
                raise RuntimeError(
                    f"Groq a retourné une réponse vide avec le modèle {model}."
                )

            return bot.clean_text(answer)

        except Exception as exc:
            last_error = exc

            # On passe au modèle suivant uniquement pour les erreurs
            # liées à la disponibilité / aux permissions du modèle.
            if _is_model_access_error(exc):
                continue

            # Les erreurs d'authentification, de quota, de connexion,
            # etc. ne doivent pas être masquées par un faux fallback.
            status = getattr(exc, "status_code", None)

            if status == 401:
                raise RuntimeError(
                    "La clé GROQ_API_KEY est invalide ou expirée. "
                    "Vérifiez votre clé API Groq."
                ) from exc

            if status == 429:
                raise RuntimeError(
                    "Le quota ou la limite de requêtes Groq a été atteint. "
                    "Veuillez réessayer plus tard."
                ) from exc

            raise RuntimeError(
                f"Erreur Groq lors de l'appel au modèle {model} : {exc}"
            ) from exc

    # Aucun modèle de la liste n'est accessible.
    raise RuntimeError(
        "Aucun modèle Groq configuré n'est actuellement accessible. "
        f"Modèles testés : {', '.join(PREFERRED_MODELS)}. "
        "Vérifiez les modèles autorisés pour votre clé/projet Groq."
    ) from last_error
