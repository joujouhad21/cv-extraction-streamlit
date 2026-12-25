# Extraction d'informations de CV

TP : **Feature Extraction + Output Parser + Streamlit + Ngrok**

L'application extrait d'un CV (PDF ou texte) des informations structurées : nom, email, téléphone, formation, compétences, projets IA, certifications et langues.

## Architecture

```
Streamlit (PC) → requests → Ngrok → FastAPI (Kaggle) → Mistral Nemo → Output Parser
```

Le modèle s'exécute uniquement sur Kaggle. Le PC affiche l'interface et envoie les données.

## Technologies

- Mistral-Nemo-Instruct-2407 (Hugging Face Transformers)
- LangChain : `PromptTemplate`, `StructuredOutputParser`, `PyPDFLoader`
- FastAPI et Uvicorn
- Ngrok (pyngrok)
- Streamlit et Requests

## Structure

```
├── app.py                          # interface Streamlit (PC)
├── requirements.txt                # dépendances du PC
├── kaggle/
│   └── feature_extraction.ipynb    # modèle, extraction et API
└── .streamlit/
    └── secrets.toml.example        # modèle de configuration
```

## 1. Lancer l'API sur Kaggle

1. Importer `kaggle/feature_extraction.ipynb` dans Kaggle.
2. Choisir le GPU **T4 x2** et activer **Internet**.
3. Dans **Add-ons → Secrets**, créer `NGROK_TOKEN` (token Ngrok) et `API_KEY` (mot de passe au choix).
4. Exécuter les cellules dans l'ordre et copier l'URL publique affichée par la dernière.

## 2. Lancer Streamlit sous Windows (PowerShell)

```powershell
py -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .streamlit\secrets.toml.example .streamlit\secrets.toml
notepad .streamlit\secrets.toml
```

Renseigner `API_URL` (URL publique) et `API_KEY` (même valeur que sur Kaggle), puis :

```powershell
.\venv\Scripts\python.exe -m streamlit run app.py
```

L'interface s'ouvre sur http://localhost:8501.

## Remarques

- Le notebook Kaggle doit rester actif pendant l'utilisation.
- La génération utilise l'échantillonnage (`do_sample=True`) : les résultats peuvent varier. En cas d'erreur 422, relancer l'extraction.
- Les tokens, les clés et les CV ne sont pas publiés dans ce dépôt.
