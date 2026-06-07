<!-- RE_SHARDSEC_GENERATED: cours complet -->

# Cours - Module 05 - Binaire hexadécimal et encodages

## Explication simple
Binaire hexadécimal et encodages apprend à observer un programme sans sortir du cadre légal. Le but n'est pas de casser un logiciel, mais de comprendre comment un programme est construit, comment il se comporte en lab et comment documenter des observations utiles.

## Explication technique
Le sujet central est : bits, bytes, hex, ASCII, Unicode, endianness et représentation mémoire. En reverse engineering défensif, la méthode consiste à identifier le fichier, calculer ses hashes, observer strings et métadonnées, comprendre les sections, fonctions ou imports, puis formuler des hypothèses. L'analyse dynamique ne se fait que sur binaires locaux ou explicitement autorisés.

## Cadre légal
Autorisé : programmes créés localement, binaires open source explicitement autorisés, samples éducatifs inoffensifs, CTF légaux et labs isolés. Interdit : cracking de logiciel commercial, bypass de licence, keygen, contournement DRM, anti-cheat, vol de secrets, extraction d'identifiants, persistance, évasion antivirus, création ou modification de malware, attaque contre un système réel.


## Vocabulaire important
- **binaire** : notion à comprendre dans le contexte de Binaire hexadécimal et encodages.
- **hexadécimal** : notion à comprendre dans le contexte de Binaire hexadécimal et encodages.
- **encodages** : notion à comprendre dans le contexte de Binaire hexadécimal et encodages.
- **bits** : notion à comprendre dans le contexte de Binaire hexadécimal et encodages.
- **bytes** : notion à comprendre dans le contexte de Binaire hexadécimal et encodages.
- **hex** : notion à comprendre dans le contexte de Binaire hexadécimal et encodages.
- **ascii** : notion à comprendre dans le contexte de Binaire hexadécimal et encodages.
- **unicode** : notion à comprendre dans le contexte de Binaire hexadécimal et encodages.
- **endianness** : notion à comprendre dans le contexte de Binaire hexadécimal et encodages.
- **représentation** : notion à comprendre dans le contexte de Binaire hexadécimal et encodages.
- **mémoire** : notion à comprendre dans le contexte de Binaire hexadécimal et encodages.
- **scope** : notion à comprendre dans le contexte de Binaire hexadécimal et encodages.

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
Binaire hexadécimal et encodages transforme bits, bytes, hex, ASCII, Unicode, endianness et représentation mémoire en compétence défensive : observer, comprendre, documenter et produire un livrable légal.
