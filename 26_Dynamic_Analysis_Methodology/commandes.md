<!-- RE_SHARDSEC_GENERATED: commandes sûres -->

# Commandes - Module 26 - Méthodologie d'analyse dynamique

## Principe
Ces commandes sont prévues uniquement pour les samples locaux du projet, des fichiers inoffensifs ou des CTF autorisés. Elles ne servent pas à contourner un logiciel commercial.

## Préparer les notes
```powershell
New-Item -ItemType Directory -Force -Path ".\notes-module-26"
New-Item -ItemType File -Force -Path ".\notes-module-26\analyse.md"
```

```bash
mkdir -p "./notes-module-26"
touch "./notes-module-26/analyse.md"
```

## Commandes adaptées au module
```bash
# Debugging uniquement sur programme local créé pour le lab
gdb ./build/hello-debug
# Dans GDB : start, info registers, bt, disassemble main, quit
```

```text
x64dbg Windows :
1. Ouvrir uniquement un programme local inoffensif compilé pour le lab.
2. Placer un breakpoint sur le point d'entrée ou main si symboles disponibles.
3. Observer registres, pile et mémoire.
4. Ne jamais charger de logiciel propriétaire ou sample réel non autorisé.
```

```powershell
# Windows lab uniquement : lecture et inventaire, aucune modification
Get-FileHash .\samples\source\hello-world.c -Algorithm SHA256
Get-ChildItem .\samples -Recurse
python .\scripts\hash-file.py .\samples\source\hello-world.c
```

```bash
# Linux lab uniquement : lecture et inventaire, aucune modification
file ./samples/source/hello-world.c
sha256sum ./samples/source/hello-world.c
python3 ./scripts/hash-file.py ./samples/source/hello-world.c
```


## Vérification légale avant action
```text
1. Le fichier m'appartient-il ou est-il explicitement autorisé ?
2. Est-ce un sample local inoffensif ou un CTF légal ?
3. Suis-je dans une VM si exécution/debugging ?
4. Ai-je un snapshot ?
5. Le résultat sera-t-il documenté sans secret ni contournement ?
```
