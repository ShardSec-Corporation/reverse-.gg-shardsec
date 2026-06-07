<!-- RE_SHARDSEC_GENERATED: lab complet -->

# Lab - Module 34 - Analyse comportementale simulée

## Objectif
Appliquer observation comportement fictif, fichiers créés simulés, logs, processus, réseau fictif, rapport et limites dans un lab légal, local et défensif.

## Prérequis
- VM Linux ou Windows selon le module.
- Samples C fournis dans `samples/source/`.
- Python pour scripts sûrs.
- Snapshot avant exécution ou debugging.

## Sécurité
Ne jamais utiliser un logiciel commercial, un binaire tiers non autorisé ou un sample réel hors lab. Les analyses dynamiques se font uniquement dans une VM.

## Règles malware défensives
- Utiliser uniquement samples simulés ou inoffensifs.
- Ne jamais exécuter de malware réel sur la machine principale.
- VM isolée, snapshot, réseau désactivé ou contrôlé.
- Dossiers partagés désactivés.
- Rapport IOC défensif uniquement.

## Installation
Installer uniquement des outils officiels : GCC/Clang, Python, Ghidra, GDB, x64dbg, file, strings, objdump, readelf, YARA selon besoin.

## Étapes
1. Créer le dossier de notes du module.
2. Vérifier que le fichier analysé est local ou autorisé.
3. Calculer le hash.
4. Identifier le type de fichier.
5. Extraire strings ou métadonnées.
6. Observer sections, imports ou fonctions selon le module.
7. Faire du debugging uniquement si le sample est local et inoffensif.
8. Rédiger les observations, hypothèses, limites et conclusion.

## Vérification
- Hash calculé.
- Type de fichier identifié.
- Observations notées.
- Hypothèses séparées des faits.
- Aucune donnée sensible publiée.
- Rapport portfolio prêt.

## Erreurs fréquentes
Mauvais scope, sample inconnu, absence de VM, conclusion trop rapide, confusion entre CTF et cible réelle, capture non nettoyée.

## Nettoyage
Fermer les outils, arrêter la VM si nécessaire, conserver les rapports, supprimer uniquement les fichiers temporaires de lab clairement identifiés.

## Checklist
- [ ] Scope légal confirmé.
- [ ] Sample local ou autorisé.
- [ ] Hash calculé.
- [ ] Analyse documentée.
- [ ] Limites indiquées.
- [ ] Portfolio nettoyé.
