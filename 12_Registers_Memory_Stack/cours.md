<!-- RE_SHARDSEC_GENERATED: cours complet -->

# Cours - Module 12 - Registres mémoire et stack

## Explication simple
Registres mémoire et stack apprend à observer un programme sans sortir du cadre légal. Le but n'est pas de casser un logiciel, mais de comprendre comment un programme est construit, comment il se comporte en lab et comment documenter des observations utiles.

## Explication technique
Le sujet central est : registres généraux, stack, heap, stack frames, return address et variables locales. En reverse engineering défensif, la méthode consiste à identifier le fichier, calculer ses hashes, observer strings et métadonnées, comprendre les sections, fonctions ou imports, puis formuler des hypothèses. L'analyse dynamique ne se fait que sur binaires locaux ou explicitement autorisés.

## Cadre légal
Autorisé : programmes créés localement, binaires open source explicitement autorisés, samples éducatifs inoffensifs, CTF légaux et labs isolés. Interdit : cracking de logiciel commercial, bypass de licence, keygen, contournement DRM, anti-cheat, vol de secrets, extraction d'identifiants, persistance, évasion antivirus, création ou modification de malware, attaque contre un système réel.


## Vocabulaire important
- **registres** : notion à comprendre dans le contexte de Registres mémoire et stack.
- **mémoire** : notion à comprendre dans le contexte de Registres mémoire et stack.
- **stack** : notion à comprendre dans le contexte de Registres mémoire et stack.
- **généraux** : notion à comprendre dans le contexte de Registres mémoire et stack.
- **heap** : notion à comprendre dans le contexte de Registres mémoire et stack.
- **frames** : notion à comprendre dans le contexte de Registres mémoire et stack.
- **return** : notion à comprendre dans le contexte de Registres mémoire et stack.
- **address** : notion à comprendre dans le contexte de Registres mémoire et stack.
- **variables** : notion à comprendre dans le contexte de Registres mémoire et stack.
- **locales** : notion à comprendre dans le contexte de Registres mémoire et stack.
- **scope** : notion à comprendre dans le contexte de Registres mémoire et stack.
- **hash** : notion à comprendre dans le contexte de Registres mémoire et stack.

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
Registres mémoire et stack transforme registres généraux, stack, heap, stack frames, return address et variables locales en compétence défensive : observer, comprendre, documenter et produire un livrable légal.
