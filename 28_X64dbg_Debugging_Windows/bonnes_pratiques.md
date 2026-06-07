<!-- RE_SHARDSEC_GENERATED: bonnes pratiques -->

# Bonnes pratiques - Module 28 - Debugging Windows avec x64dbg

## Liste principale
- Définir le scope avant l'analyse.
- Utiliser uniquement des samples locaux ou autorisés.
- Calculer SHA256 avant toute analyse.
- Conserver les fichiers dans un dossier de lab.
- Créer un snapshot avant analyse dynamique.
- Désactiver les dossiers partagés pour labs sensibles.
- Privilégier l'analyse statique pour samples suspects.
- Documenter outils, versions et environnement.
- Séparer observations, hypothèses et conclusions.
- Écrire des rapports compréhensibles.
- Ne jamais publier de secrets.
- Ne jamais contourner licence, DRM ou anti-cheat.
- Utiliser CTF et crackmes uniquement s'ils sont légaux.
- Nettoyer les captures avant publication.
- Rappeler les limites du lab.
- Ne pas transformer un sample en outil fonctionnel.
- Favoriser les IOC fictifs ou de lab.
- Tester les scripts sur fichiers inoffensifs.
- Préparer un README portfolio honnête.
- Expliquer la valeur défensive du travail.

## Application au module
Pour interface, lancer programme local, breakpoints, step over, step into, registers, memory dump et programme de lab, la bonne pratique consiste à produire une analyse reproductible : scope, hash, outils, observations, hypothèses, limites, conclusion et recommandations défensives.
