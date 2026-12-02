# DECISIONS — MAESTRO
Révision 2026-12-02

| ID | Décision et autorité | Portée |
|---|---|---|
| MAE-D01 | Directive du propriétaire du 2 décembre : adoption AGENTIQUE-AI V1.0.0 au commit f28d48251cc1a695f2d01fc9e2c4efd78c6556eb | Cinq copies locales indépendantes par dépôt, MASTER lecture seule |
| MAE-D02 | Directive du propriétaire : nouveau Bureau expérimenté et RoadMap précise ; Guardian = un fichier de contrôle de progression, rien de plus | Supersède l'ancien plan de développement de moteurs Guardian. Préserver les historiques et contrôles produit |
| MAE-D03 | Directive du propriétaire : nettoyage radical puis développement fonctionnel et design à partir de références EddarsGlobal | Aucune autorisation implicite de détruire une source unique, d'exposer des secrets ou de publier en production |
| MAE-D04 | Décision conservée : modèle primaire local unique, sans override de mission ni fallback silencieux ; Internet et autres projets non interrompus | Ne pas relancer la procédure de déconnexion FIX11 |
| MAE-D05 | Choix technique d'adoption : branches dédiées, Core = référentiel documentaire unique | Pas de merge automatique ni de remplacement des worktrees sales ; installation locale à confirmer |

Les critères précis et l'ordre sont instanciés dans ROADMAP.md en application de la directive du propriétaire. Toute modification substantielle future nécessite son accord ou une délégation explicite enregistrée. Aucun acteur fictif, aucune certification ou autorisation de production déduite d'un fichier. Ancien historique : https://github.com/eddarsglobal/maestro-gateway/issues/4 et RoadMaps aux commits d'origine (CONTEXT.md).
