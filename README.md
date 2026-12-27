# analyste-csv

Agent conversationnel d'analyse de données (Agents SDK Mistral). Vous lui donnez un lien vers un
fichier CSV de votre Google Drive et vous lui posez des questions en langage naturel : il récupère
le fichier avec **votre** connexion Google Drive et répond avec des chiffres réels.

## Capacités (fixes, volontairement limitées)

| Outil | Rôle |
|---|---|
| `load_csv` | Valide le contenu CSV : colonnes, nombre de lignes, aperçu |
| `describe_columns` | Type inféré de chaque colonne, valeurs nulles, distincts, échantillons |
| `filter_rows` | Filtre des lignes (`eq`, `neq`, `gt`, `gte`, `lt`, `lte`, `contains`) |
| `aggregate_by_group` | Agrégats par groupe (`count`, `sum`, `avg`, `min`, `max`) |

Plus le connecteur `google_drive_mcp` pour chercher et **lire** les fichiers Drive.

## Garanties de sécurité

- **Pas d'exécution de code arbitraire** : l'agent n'a pas de sandbox, pas d'environnement shell.
  Seuls les 4 outils ci-dessus (pur Python stdlib, sans réseau ni filesystem) et les outils de
  lecture du connecteur Drive sont disponibles.
- **Lecture seule sur Drive** : les instructions de l'agent interdisent de créer, copier ou
  modifier des fichiers.
- **Chiffres traçables** : l'agent doit s'appuyer sur un résultat d'outil pour chaque nombre.
- La mémoire est portée par la session de conversation : le fichier en cours et l'historique sont
  conservés entre vos questions (session durable Mistral, 4 h d'inactivité / 24 h max).

## Développement local

Prérequis : `uv`, une clé API Mistral (à créer sur https://console.mistral.ai/api-keys et à mettre
dans `.env` as `MISTRAL_API_KEY` — le fichier `.env` est ignoré par git).

```bash
cp .env.example .env   # puis renseignez votre clé
uv sync
uv run pytest          # tests unitaires des 4 outils
uv run agents chat     # discussion locale avec l'agent
```

## Déploiement (Mistral Cloud, géré)

Le déploiement se fait depuis le commit poussé sur GitHub :

```bash
uv run --env-file .env agents deploy
```

Prérequis : plan Pay-as-you-go ou Enterprise, rôle Workspace avec accès Workflows, connecteur
GitHub connecté dans Mistral Studio avec l'app Mistral GitHub App installée sur ce dépôt.

## Interaction via Vibe

Une fois déployé, l'agent s'appelle par son nom `analyste-csv` :

```bash
uv run agents chat analyste-csv     # chat dans le terminal
```

ou depuis votre application Python :

```python
from mistralai import agents

agent = agents.Agent.load_from(agent_name="analyste-csv")
result = await agent.run("Quel est le total des ventes par ville ?")
```

L'agent est également accessible depuis Vibe Code Web.
