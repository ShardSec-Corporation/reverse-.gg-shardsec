<!-- RE_SHARDSEC_GENERATED: cours complet -->

# Cours - Module 35 - IOC YARA et Sigma basics

## Explication simple
IOC YARA et Sigma basics apprend à observer un programme sans sortir du cadre légal. Le but n'est pas de casser un logiciel, mais de comprendre comment un programme est construit, comment il se comporte en lab et comment documenter des observations utiles.

## Explication technique
Le sujet central est : IOC, hash, domaine fictif, chemin, YARA basique, Sigma basique, détection défensive et faux positifs. En reverse engineering défensif, la méthode consiste à identifier le fichier, calculer ses hashes, observer strings et métadonnées, comprendre les sections, fonctions ou imports, puis formuler des hypothèses. L'analyse dynamique ne se fait que sur binaires locaux ou explicitement autorisés.

## Cadre légal
Autorisé : programmes créés localement, binaires open source explicitement autorisés, samples éducatifs inoffensifs, CTF légaux et labs isolés. Interdit : cracking de logiciel commercial, bypass de licence, keygen, contournement DRM, anti-cheat, vol de secrets, extraction d'identifiants, persistance, évasion antivirus, création ou modification de malware, attaque contre un système réel.

## Sécurité du lab
Le lab doit être une VM isolée avec snapshot, réseau désactivé ou contrôlé, dossiers partagés désactivés et aucun secret présent. Ne jamais exécuter un sample réel sur la machine principale.

## Type d'analyse
Analyse statique, comportementale simulée, IOC, YARA, Sigma conceptuel et rapport défensif.

## Ce qui est autorisé
Analyse défensive, fichiers inoffensifs, samples simulés, CTF autorisés et environnement isolé.

## Ce qui est interdit
Exécution non contrôlée, malware réel hors lab, modification offensive, évasion, persistance, vol de données et transformation d'un sample en outil fonctionnel.

## Indicateurs défensifs
- hash ;
- strings ;
- imports ;
- domaines fictifs ;
- chemins ;
- clés de registre fictives ;
- fichiers créés simulés ;
- comportements simulés.

## Détection
Utiliser YARA/Sigma/logs de manière basique pour reconnaître des motifs fictifs ou de lab. Ne pas écrire de règles destinées à cacher ou améliorer un malware.

## Rapport professionnel
Résumé, règles du lab, fichier analysé, hashes, type, observations statiques, comportements simulés, IOC fictifs, impact potentiel, détection, recommandations, limites et conclusion.


## Vocabulaire important
- **ioc** : notion à comprendre dans le contexte de IOC YARA et Sigma basics.
- **yara** : notion à comprendre dans le contexte de IOC YARA et Sigma basics.
- **sigma** : notion à comprendre dans le contexte de IOC YARA et Sigma basics.
- **hash** : notion à comprendre dans le contexte de IOC YARA et Sigma basics.
- **domaine** : notion à comprendre dans le contexte de IOC YARA et Sigma basics.
- **fictif** : notion à comprendre dans le contexte de IOC YARA et Sigma basics.
- **chemin** : notion à comprendre dans le contexte de IOC YARA et Sigma basics.
- **basique** : notion à comprendre dans le contexte de IOC YARA et Sigma basics.
- **détection** : notion à comprendre dans le contexte de IOC YARA et Sigma basics.
- **défensive** : notion à comprendre dans le contexte de IOC YARA et Sigma basics.
- **faux** : notion à comprendre dans le contexte de IOC YARA et Sigma basics.
- **positifs** : notion à comprendre dans le contexte de IOC YARA et Sigma basics.

## Pourquoi ce module est important
Le reverse engineering professionnel sert à comprendre, documenter, sécuriser et détecter. Il aide à analyser des logiciels internes, des challenges CTF légaux, des comportements suspects ou des samples simulés sans produire d'abus.

## Concepts essentiels
- **Binaire** : fichier contenant du code machine ou des données structurées.
- **Hash** : empreinte permettant l'identification et la traçabilité.
- **String** : chaîne lisible extraite d'un fichier.
- **Section** : zone structurée d'un exécutable.
- **Import** : fonction externe utilisée par un programme.
- **Debugger** : outil d'observation contrôlée pendant l'exécution.
- **Snapshot** : point de restauration du lab.
- **IOC** : indicateur défensif de compromission ou de comportement suspect.

## Exemple concret
Tu compiles `hello-world.c` en debug et release, tu compares les hashes, tu extrais les strings, tu observes les sections avec un outil adapté, puis tu écris un rapport expliquant les différences sans toucher à un logiciel tiers.

## Outils utilisés
- file, strings, hexdump : identification et lecture basique.
- GCC/Clang : compilation de samples locaux.
- Ghidra, Cutter, Rizin, IDA Free : navigation statique autorisée.
- GDB ou x64dbg : debugging de programmes locaux inoffensifs.
- Python : automatisation sûre d'inventaire et de rapports.
- YARA/Sigma : détection défensive sur motifs fictifs ou de lab.

## Résumé final
IOC YARA et Sigma basics transforme IOC, hash, domaine fictif, chemin, YARA basique, Sigma basique, détection défensive et faux positifs en compétence défensive : observer, comprendre, documenter et produire un livrable légal.
