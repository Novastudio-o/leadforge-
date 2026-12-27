# Kit de livrabilité Sparkana

Trois livrables pour fiabiliser la livraison des RDV qualifiés du camp Sparkana
(envois du **4 janvier 2027**, objectif **5 RDV qualifiés**).

| Fichier | Usage |
|---|---|
| `spec-fiches-illias.md` | Critères d'acceptation des 25 fiches à transmettre à Illias |
| `checklist-qualification-rdv.md` | Définition objective d'un « RDV qualifié » (4 critères cumulatifs + traçabilité) |
| `tracker-livraison.csv` | Tracker de livraison : 25 lignes pré-remplies (SPK-01 à SPK-25), à importer dans Google Sheets ou Excel |

## Utilisation du tracker

- **statut** : `a_envoyer` → `envoye` → `rdv_obtenu` → `rdv_qualifie` ; ou `litige` / `doublon`.
- Un RDV passe en `rdv_qualifie` uniquement si les 4 critères de la checklist sont remplis
  (`decideur_confirme`, `besoin_verifie`, `creneau_confirme` = `oui`, `doublon` = `non`)
  et qu'un `compte_rendu` est renseigné.
- `motif_non_qualifie` est obligatoire dès qu'un RDV obtenu n'est pas qualifié.
- Le fichier est compatible avec l'agent `analyste-csv` : une fois rempli, on pourra lui poser
  des questions du type « combien de RDV qualifiés par statut ? ».
