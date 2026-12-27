# Kit de livrabilité Crénage

Trois livrables pour fiabiliser la livraison des RDV qualifiés du camp **Crénage**
(envois du **4 janvier 2027**, objectif **5 RDV qualifiés**).

Séparation stricte par client : **1 client = 1 dossier = 1 fichier Google Sheets**.
Ce dossier ne concerne que Crénage. Le dossier Sparkana / Kamal Bentama (Lumileo SASU) est
traité séparément dans `Suivi_Sparkana_2027` (Google Sheets), sans mélange de données.

| Fichier | Usage |
|---|---|
| `spec-fiches-crenage.md` | Critères d'acceptation des 25 fiches Crénage à transmettre à Illias |
| `checklist-qualification-rdv.md` | Définition objective d'un « RDV qualifié » (4 critères cumulatifs + traçabilité) |
| `suivi_crenage_2027.csv` | Tracker de livraison Crénage : 25 lignes pré-remplies (CRE-01 à CRE-25), importable dans Google Sheets |

Le tracker Crénage est aussi disponible directement dans Google Drive sous le nom
**`Suivi_Crenage_2027`**.

## Utilisation du tracker

- **statut** : `a_envoyer` → `envoye` → `rdv_obtenu` → `rdv_qualifie` ; ou `litige` / `doublon`.
- Un RDV passe en `rdv_qualifie` uniquement si les 4 critères de la checklist sont remplis
  (`decideur_confirme`, `besoin_verifie`, `creneau_confirme` = `oui`, `doublon` = `non`)
  et qu'un `compte_rendu` est renseigné.
- `motif_non_qualifie` est obligatoire dès qu'un RDV obtenu n'est pas qualifié.
- Le fichier est compatible avec l'agent `analyste-csv` : une fois rempli, on pourra lui poser
  des questions du type « combien de RDV qualifiés ? », en précisant le client Crénage.
