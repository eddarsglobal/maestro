# ARCHITECTURE — MAESTRO
Révision 2026-12-02. Architecture cible à réconcilier avec les sources à MAE-001, pas attestation de fonctionnement.

UI React existante → Gateway local (sessions, permissions, conversation, mission, streaming, annulation) → Core (raisonnement, planification, exécution gouvernée) → modèle primaire local configuré et outils autorisés → vérifications produit AY/TX → résultat et persistance. Contrats explicites et erreurs visibles; aucun cloud implicite, fallback silencieux ou override de modèle par requête. Isolation des workspaces, limites d'accès et autorisations restent des mécanismes PRODUIT. Les trois fichiers de gouvernance sont des instructions documentaires; ils ne constituent pas une couche runtime. Réutiliser les interfaces réelles plutôt que reconstruire les trois composants.

## Références de design EddarsGlobal identifiées
Les README ont été consultés le 2 décembre; les identités Git des README sont indiquées pour traçabilité, non pour imposer une dépendance. Vérifier la révision exacte du code choisi, sa licence et son coût avant adoption. Réutilisation incrémentale, hors ligne et compatible avec la stack existante.
| Dépôt | Apport candidat | README blob |
|---|---|---|
| [ui](https://github.com/eddarsglobal/ui) | shadcn/ui : composants personnalisables, composition et cohérence | 35657b37e0ef00aa7b477896d51a8fd0d5af8f49 |
| [primitives](https://github.com/eddarsglobal/primitives) | Radix : focus, clavier, dialogues accessibles | 1c9ac6cbfea839808d9bd0390389b09ffafb82d2 |
| [lucide](https://github.com/eddarsglobal/lucide) | Iconographie cohérente | b0da062d6b53cc56dc13bcfdcffbb6ccad39986b |
| [motion-design-skill](https://github.com/eddarsglobal/motion-design-skill) | Timing, easing, transitions et intention | 60a9288f8914300e641fcfe774f4edae2f68fccc |
| [modern-web-guidance](https://github.com/eddarsglobal/modern-web-guidance) | APIs web modernes, compatibilité et bonnes pratiques | 6d3cd6f52e887bab122adc7fef313a30fd0f0df3 |
| [EddarsGlobalWebSite](https://github.com/eddarsglobal/EddarsGlobalWebSite) | Identité EddarsGlobal, thèmes, internationalisation, RTL et reduced motion | e57aaae5692196d7b67b4175fade341a2521fc74 |
| [penpot](https://github.com/eddarsglobal/penpot) | Référence de workflow design ouvert et prototypage, si utile | 831eaf8d8a80425af6658b87bc7695043081fe0f |
| [stitch-skills](https://github.com/eddarsglobal/stitch-skills) | Étude des méthodes de design; aucune dépendance Stitch/cloud autorisée par défaut | e04cc601676a772474a023ba30e7064e6cf23dab |

## Direction UX
Design system unique (tokens couleurs, contraste, typographie, spacing, états, rayon, icônes) inspiré des interfaces macOS/Windows modernes sans imitation de marque. Light/Dark/System, navigation clavier et focus visible, contrastes WCAG AA, RTL et langues historiques, responsive. Composer avec streaming, arrêt et erreurs explicites; workspace avec aperçu des diffs, autorisations contextuelles et résultat testable; aucune animation bloquante ou répétitive. Benchmarks reproductibles avec les concurrents (temps, actions, erreurs, latence, accessibilité et fluidité) sur scénarios identiques. Ne déclarer une supériorité que si les mesures la soutiennent.
