<!-- RE_SHARDSEC_GENERATED: commandes sûres -->

# Commandes - Module 10 - Builds debug symbols et optimisations

## Principe
Ces commandes sont prévues uniquement pour les samples locaux du projet, des fichiers inoffensifs ou des CTF autorisés. Elles ne servent pas à contourner un logiciel commercial.

## Préparer les notes
```powershell
New-Item -ItemType Directory -Force -Path ".\notes-module-10"
New-Item -ItemType File -Force -Path ".\notes-module-10\analyse.md"
```

```bash
mkdir -p "./notes-module-10"
touch "./notes-module-10/analyse.md"
```

## Commandes adaptées au module
```bash
# Compilation locale de samples éducatifs inoffensifs
mkdir -p ./build
gcc -g -O0 ./samples/source/hello-world.c -o ./build/hello-debug
gcc -O2 ./samples/source/hello-world.c -o ./build/hello-release
file ./build/hello-debug
strings ./build/hello-debug | head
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
