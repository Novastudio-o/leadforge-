# Checklist « RDV qualifié » — camp Crénage

Un RDV n'est compté comme **qualifié** que si **tous** les critères ci-dessous sont vérifiés.
Critère non respecté = RDV non compté, avec le motif noté dans `suivi_crenage_2027.csv`
(jamais de litige « subjectif » : le motif est toujours documenté).

## Les 4 critères cumulatifs

1. **Décideur joignable** — la personne rencontrée est bien la décideuse ou a le pouvoir de
   décision sur l'achat. Un relai, un assistant ou un interlocuteur sans mandat ne compte pas.
2. **Besoin vérifié** — le besoin a été **exprimé pendant l'échange** (problème concret, contexte,
   attente). Un besoin supposé ou déduit ne compte pas.
3. **Créneau confirmé** — date et heure du RDV **confirmées des deux côtés** pendant l'échange
   (pas « je vous rappelle » ou « à voir »). Un rappel la veille est recommandé pour sécuriser.
4. **Pas de doublon** — ce RDV n'a pas déjà été booké pour le même prospect dans une campagne
   précédente ou dans le même lot. Vérifier dans le tracker avant de compter.

## Traçabilité obligatoire

- Chaque RDV qualifié a un **compte rendu court** (2-3 lignes : qui, besoin exprimé, créneau) collé
  ou lié dans le tracker, colonne `compte_rendu`.
- Les 3 cases `decideur_confirme`, `besoin_verifie`, `creneau_confirme` sont remplies `oui`.
- Colonne `doublon` à `non`.

## Comptage de la livraison

- **Objectif : 5 RDV qualifiés** dans le délai du camp Crénage.
- Seuls les RDV avec les 4 critères + traçabilité complète comptent dans les 5.
- Tout RDV obtenu mais non qualifié est suivi séparément (statut `rdv_obtenu`, motif rempli) :
  il alimente l'amélioration du processus, pas la contestation.
