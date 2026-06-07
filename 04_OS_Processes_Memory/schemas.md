<!-- RE_SHARDSEC_GENERATED: schemas -->

# Schémas - Module 04 - OS processus et mémoire

## Flux d'analyse reverse défensive
```text
scope légal -> fichier autorisé -> hash -> type -> strings -> sections/imports -> hypothèses -> rapport
```

## Analyse dynamique safe
```text
VM isolée -> snapshot -> sample local inoffensif -> debugger -> observation -> arrêt -> notes -> rollback si besoin
```

## Carte mentale
```text
OS processus et mémoire
├── sujet : processus, threads, modules, handles, mémoire, fichiers, permissions et appels système
├── cadre : lab, CTF légal, sample local
├── statique : hash, strings, imports, sections
├── dynamique : debugger contrôlé, programme local
├── défense : IOC fictifs, YARA/Sigma basique, rapport
└── portfolio : write-up propre sans information sensible
```
