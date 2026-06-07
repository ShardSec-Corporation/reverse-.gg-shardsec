<!-- RE_SHARDSEC_GENERATED: schemas -->

# Schémas - Module 28 - Debugging Windows avec x64dbg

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
Debugging Windows avec x64dbg
├── sujet : interface, lancer programme local, breakpoints, step over, step into, registers, memory dump et programme de lab
├── cadre : lab, CTF légal, sample local
├── statique : hash, strings, imports, sections
├── dynamique : debugger contrôlé, programme local
├── défense : IOC fictifs, YARA/Sigma basique, rapport
└── portfolio : write-up propre sans information sensible
```
