# Spec « fiche propre » — camp Crénage (25 fiches)

Document de référence pour la préparation des 25 fiches **Crénage** par Illias, avant l'envoi du
**4 janvier 2027**. Une fiche est acceptée uniquement si **tous** les critères ci-dessous sont
respectés.

## 1. Format

- Un tableau unique (CSV ou Google Sheets), **une ligne par prospect**, avec une ligne d'en-têtes.
- Colonnes normalisées, dans cet ordre :
  `fiche_id | nom_complet | fonction | entreprise | email | telephone | secteur | source | date_collecte`
- `fiche_id` au format `CRE-01` à `CRE-25`, sans trou ni doublon.

## 2. Contenu obligatoire (aucun champ critique vide)

- **nom_complet** : prénom + nom de la personne, pas « service commercial » ou « contact ».
- **fonction** : titre exact dans l'entreprise. Le prospect doit être **décideur ou avoir un pouvoir
  d'influence réel** sur l'achat — pas un assistant, un standardiste ou un relai sans mandat.
- **entreprise** : raison sociale complète.
- **email** : email **professionnel direct** de la personne (domaine de l'entreprise), jamais une
  adresse générique type `contact@` ou `info@`, jamais une adresse personnelle (gmail, etc.).
- **telephone** : ligne directe de la personne, format international (`+33 …`).
- **secteur** : activité de l'entreprise en une ligne.
- **source** : où la donnée a été trouvée (site, LinkedIn, annuaire…).
- **date_collecte** : date à laquelle la fiche a été établie (format AAAA-MM-JJ).

## 3. Qualité des données

- **Fraîcheur** : informations collectées depuis **moins de 90 jours**.
- **Vérifiabilité** : chaque fiche doit pouvoir être vérifiée en ligne (site entreprise + profil
  professionnel cohérents avec nom, fonction et entreprise).
- **Zéro doublon** : aucun prospect ne doit apparaître deux fois, y compris sous une variante de nom
  ou une adresse email différente de la même personne.
- **Exactitude** : aucune information inventée ou approximative (« circa », « probablement »).

## 4. Critère d'acceptation du lot

Le lot de 25 fiches Crénage n'est validé que si :

1. 25 lignes présentes, `fiche_id` de CRE-01 à CRE-25 ;
2. aucun champ obligatoire vide ;
3. zéro doublon de personne ;
4. au moins un email professionnel direct et un téléphone direct par fiche.

Toute fiche refusée est corrigée **avant** le 4 janvier ; pas d'envoi d'une fiche non conforme.
