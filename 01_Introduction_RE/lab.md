<!-- RE_SHARDSEC_GENERATED: lab complet -->

# Lab - Module 01 - Introduction au reverse engineering

## Objectif
Appliquer définition, usages légaux, usages défensifs, différence RE, debugging, analyse malware, CTF, limites légales, métiers liés et méthode d'apprentissage dans un lab légal, local et défensif.

## Prérequis
- VM Linux ou Windows selon le module.
- Samples C fournis dans `samples/source/`.
- Python pour scripts sûrs.
- Snapshot avant exécution ou debugging.

## Sécurité
Ne jamais utiliser un logiciel commercial, un binaire tiers non autorisé ou un sample réel hors lab. Les analyses dynamiques se font uniquement dans une VM.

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
