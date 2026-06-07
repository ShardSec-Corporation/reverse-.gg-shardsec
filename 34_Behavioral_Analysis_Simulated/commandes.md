<!-- RE_SHARDSEC_GENERATED: commandes sûres -->

# Commandes - Module 34 - Analyse comportementale simulée

## Principe
Ces commandes sont prévues uniquement pour les samples locaux du projet, des fichiers inoffensifs ou des CTF autorisés. Elles ne servent pas à contourner un logiciel commercial.

## Préparer les notes
```powershell
New-Item -ItemType Directory -Force -Path ".\notes-module-34"
New-Item -ItemType File -Force -Path ".\notes-module-34\analyse.md"
```

```bash
mkdir -p "./notes-module-34"
touch "./notes-module-34/analyse.md"
```

## Commandes adaptées au module
```powershell
# Triage défensif sur fichiers inoffensifs ou simulés uniquement
python .\scripts\hash-file.py .\samples\source\string-check-demo.c
python .\scripts\extract-strings-basic.py .\samples\source\string-check-demo.c
python .\scripts\ioc-report-generator.py --output .\lab-ioc-report.md
```

```bash
# Triage statique safe : aucun sample réel exécuté
python3 ./scripts/hash-file.py ./samples/source/string-check-demo.c
python3 ./scripts/extract-strings-basic.py ./samples/source/string-check-demo.c
python3 ./scripts/ioc-report-generator.py --output ./lab-ioc-report.md
```


## Vérification légale avant action
```text
1. Le fichier m'appartient-il ou est-il explicitement autorisé ?
2. Est-ce un sample local inoffensif ou un CTF légal ?
3. Suis-je dans une VM si exécution/debugging ?
4. Ai-je un snapshot ?
5. Le résultat sera-t-il documenté sans secret ni contournement ?
```
