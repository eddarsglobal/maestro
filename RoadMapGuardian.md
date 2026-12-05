# RoadMapGuardian — Contrôle de progression MAESTRO
Un seul fichier documentaire. Son unique rôle est de contrôler que le point de ROADMAP.md est réellement appliqué avant le passage au point suivant. Ni agent autonome, ni programme, ni moteur, ni service, ni architecture additionnelle.

## Contrôle
Pour le point courant uniquement :
1. Lire son ID, ses critères d'acceptation, ses dépendances et la dernière décision autorisée.
2. Examiner les preuves effectives du travail livré; vérifier que toutes les conditions obligatoires sont satisfaites et que les contraintes applicables sont respectées.
3. Enregistrer un verdict simple : **PASS** si toutes les conditions sont remplies, **REMEDIATE** si un défaut précis doit être corrigé, **BLOCK** si une preuve/prérequis/autorisation manque.
4. Si PASS, marquer ce point DONE dans ROADMAP.md et admettre le suivant. Sinon conserver le point courant et indiquer le critère non satisfait et l'action de reprise minimale. Ne jamais modifier les critères pour faire passer un point.

Un ancien test, un hash, HTTP 200 ou un texte PASS ne prouve pas une condition fonctionnelle non observée. La production exige toujours sa décision explicite distincte. Les contrôles de sécurité du produit ne sont pas supprimés. Pas de sous-projet ni de code Guardian; les anciens scripts restent historiques jusqu'au nettoyage MAE-001 et ne sont plus l'autorité de progression.

## Registre minimal
| Point | Verdict | Preuve / motif | Point suivant |
|---|---|---|---|
| MAE-001 | PASS | Inventaire local/Web, 109 chemins consolidés, trois anciens scripts archivés/retirés, branches candidates activées propres, réserve 200 Go contrôlée à l'intégration, UPDATE-0001 adopté localement 3/3; preuves natives et décisions du [Bureau](https://github.com/eddarsglobal/maestro-gateway/issues/4). Sources candidates locales non publiées; publication et qualification de livraison restent distinctes. | MAE-002 admis |
| MAE-002 | BLOCK | Démarrage intégré, identité runtime et refus modèle absent non encore observés. Action immédiate : utiliser les sources locales exactes et dépendances existantes, construire l'UI et démarrer le Gateway en boucle locale. | MAE-003 non admis |

Actualiser une ligne avec les preuves pertinentes (commit ou artefact durable), sans générer de moteur, journal parallèle ni nouvelle bureaucratie.

## UPDATE-0003 — Contrôle de portée de l'activation
Appliquer SPEC-263–266 dans les contrôles existants : révision adoptée, récupération réelle, application observable et portée qualifiée. Distinguer adoption, activation, application, revue indépendante et enforcement. Preuve nécessaire manquante : NOT_VERIFIED ou BLOCK pour la prétention/transition concernée, sans bloquer le travail indépendant sûr. Une auto-évaluation n'est pas une certification indépendante. Vérifier la participation/invocation et les contributions avant toute prétention d'exécution Bureau; vérifier la prise en compte des constatations stratégiques avant décision et l'autorité de tout amendement RoadMap. Aucun nouveau moteur ni étape universelle.
