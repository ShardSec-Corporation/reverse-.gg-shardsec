<!-- RE_SHARDSEC_GENERATED: schemas -->

# Schémas - Module 35 - IOC YARA et Sigma basics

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
IOC YARA et Sigma basics
├── sujet : IOC, hash, domaine fictif, chemin, YARA basique, Sigma basique, détection défensive et faux positifs
├── cadre : lab, CTF légal, sample local
├── statique : hash, strings, imports, sections
├── dynamique : debugger contrôlé, programme local
├── défense : IOC fictifs, YARA/Sigma basique, rapport
└── portfolio : write-up propre sans information sensible
```
