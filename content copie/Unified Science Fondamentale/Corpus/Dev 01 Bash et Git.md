---
title: Dev 01 Bash et Git
tags: [dev, bash, git, github, automatisation]
---

# Bash et Git

> [!abstract] En bref
> Bash = langage du shell (commandes, tubes, scripts). Git = base de **snapshots** chaînés (graphe orienté acyclique de commits) + étiquettes mobiles (branches, `HEAD`). On retient: le modèle d'exécution (découpage en mots, redirections, codes de retour), les pièges de quoting, le modèle à 4 zones de Git, et le projet « Bibliothèque » (branche orpheline + worktree + `push --force` gardé). Tout ce qui est affirmé ici a été rejoué (scripts exécutés avec un dépôt distant local); les corrections sont en fin de note.

Suite du parcours: [[Dev 02 Web HTML CSS JS Django]] (le serveur que Git déploie), [[Dev 03 SQL]] (la base de métadonnées de la bibliothèque), [[Calcul 03 Julia C++ et performance]] (`make`, cron, hooks pour un pipeline reproductible).

## 1. Bash: modèle mental

Le shell **lit une ligne, la découpe en mots, développe** (variables, `$(...)`, jokers `*`, accolades `{a,b}`), puis lance le programme. Les jokers et les variables non guillemetées sont développés **avant** l'appel: c'est la source de presque tous les bugs.

| Besoin | Commande | Piège |
|---|---|---|
| lister / se déplacer | `ls -la`, `cd -`, `pwd` | `cd` dans un script ne change pas le shell appelant |
| copier / déplacer | `cp -r`, `mv` (renomme aussi), `mkdir -p` | `rm` : pas de corbeille; `ls *.tmp` avant `rm *.tmp` |
| rediriger | `>` écrase, `>>` ajoute, `2>`, `> f 2>&1` | `2>&1 > f` n'est **pas** équivalent (ordre!) |
| tube | `a \| b` | seul `stdout` passe, sauf `2>&1` |
| chercher | `grep -rn mot dir`, `find dir -name '*.pdf' -size +1M` | `-size +1M` compte par blocs arrondis **vers le haut** |
| transformer | `sed 's/a/b/g'`, `awk -F, '{s+=$3} END{print s}'`, `cut`, `sort`, `uniq -c` | `uniq` ne regroupe que des lignes **adjacentes**: trier d'abord |

Exemple de pipeline (compter les PDF par dossier): `find articles -name '*.pdf' | cut -d/ -f2 | sort | uniq -c | sort -rn`.

### Variables, quoting, arguments

- Affectation **sans espace**: `nom="Mon Etude"`. `"$x"` substitue; `'$x'` est littéral; `$(cmd)` capture la sortie.
- **Toujours** `"$var"`: sinon l'espace (ou un `*`) coupe/développe. `rm $f` avec `f="a b"` supprime deux fichiers distincts.
- `$1 $2`, `$#` (nombre), `"$@"` (tous, préservés mot à mot), `${1:-défaut}`.
- Tests: `[ -f f ]`, `[ -d d ]`, `[ -z "$s" ]`; **nombres** `-eq -gt -lt`, **chaînes** `= !=`. `[[ ... ]]` (bash) évite le découpage et autorise `==` avec motifs.

### Codes de retour et mode strict

Chaque commande renvoie un code (`$?`): 0 = succès. `if cmd; then` teste ce code.

```bash
#!/usr/bin/env bash
set -euo pipefail      # -e: stop à la 1re erreur; -u: variable non définie = erreur; pipefail: échec d'un maillon du tube
```

> [!warning] `set -e` n'est pas un filet complet
> `-e` est **ignoré** dans le test d'un `if`, dans une liste `a && b` (sauf la dernière commande), et le code d'un `local x=$(cmd)` est celui de `local`, pas de `cmd`. Écrire `local x; x=$(cmd)` pour que l'échec compte. Ne pas compter sur `-e` pour la logique; tester explicitement ce qui compte.

Squelette d'un script robuste: shebang, `set -euo pipefail`, `chmod +x`, `bash -n s.sh` (syntaxe), puis `./s.sh args`. L'accolade `mkdir -p tp/{a,b,c}` est une extension **bash**: un `sh` strict (dash) crée un dossier littéral `{a,b,c}`.

### Retrouver son dossier, quel que soit le répertoire courant

```bash
RACINE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
```

### cron

5 champs `min heure jour mois jour_semaine`. Environnement **minimal** (pas de `PATH` habituel, pas de locale): chemins absolus, `>> log 2>&1`, tester avec `env -i`. Dans une crontab, `%` est spécial: écrire `\%` (`date +\%F`). macOS: `launchd`.

> [!example]- Exemple: sauvegarde datée et comptage par extension (testés)
> ```bash
> # td1_sauvegarde.sh : copie datée dans backups/
> set -euo pipefail
> [ $# -eq 1 ] && [ -f "$1" ] || { echo "Usage : $0 fichier" >&2; exit 1; }
> mkdir -p backups; nom="$(basename "$1")"; h="$(date +%Y%m%d_%H%M%S)"
> if [[ "$nom" == *.* ]]; then dest="backups/${nom%.*}_${h}.${nom##*.}"; else dest="backups/${nom}_${h}"; fi
> cp -- "$1" "$dest" && echo "✔ $dest"
> ```
> ```bash
> # td1_compte.sh : nombre de fichiers par extension
> find "$1" -type f | sed -E 's/.*\.([^./]+)$/\1/; t; s/.*/(sans extension)/' | sort | uniq -c | sort -rn
> ```
> Le `t;` saute la substitution suivante si la première a réussi. Limite relevée au test: un fichier caché `.hidden` est compté avec l'extension « hidden ».

## 2. Git: le modèle

Un **commit** = snapshot complet de l'arbre + pointeur vers son(ses) parent(s), identifié par une empreinte (hash). Une **branche** est juste une étiquette mobile vers un commit; `HEAD` désigne la branche (ou le commit) courant. Git ne stocke pas des « diffs »: il stocke des instantanés (compressés, dédupliqués).

```
dossier de travail --git add--> index --git commit--> dépôt local (.git) --git push--> distant (origin)
                                                     <--fetch / pull--
```

- **GitHub n'est pas Git**: GitHub héberge des dépôts et ajoute issues, pull requests, Pages, Actions.
- Tout (commit, log, branches) marche hors ligne.

### Cycle quotidien

```bash
git config --global user.name "…"; git config --global user.email "…"
git config --global init.defaultBranch main     # même branche par défaut partout
git init; git status; git add f; git commit -m "Ajoute le calcul de distance"
git log --oneline --graph; git diff; git diff --staged
git switch -c essai; …; git switch main; git merge essai; git branch -d essai
```

Conflit = deux modifications de la même zone: Git écrit `<<<<<<<`, `=======`, `>>>>>>>`; choisir, supprimer les marqueurs, `git add`, `git commit`.

**Messages de commit**: une idée par commit, verbe à l'impératif/présent, moins de 70 caractères, « quoi et pourquoi ». Éviter les notes de travail (`./run.sh 8`): tester d'abord, committer une fois.

### Synchroniser

| Commande | Effet |
|---|---|
| `git clone url` | copie complète |
| `git remote add origin url`, `git push -u origin main` | relie et mémorise `main ↔ origin/main` |
| `git fetch` | télécharge sans toucher au travail (prudent) |
| `git pull` | `fetch` + fusion; `--rebase` rejoue tes commits par-dessus |

Authentification par **SSH**: `ssh-keygen -t ed25519`, déposer la clé **publique** (`.pub`) sur GitHub, tester `ssh -T git@github.com`. Ne jamais partager la clé privée.

### Annuler, retrouver

| Situation | Commande |
|---|---|
| fichier modifié non commité | `git restore f` |
| retirer de l'index | `git restore --staged f` |
| corriger le dernier commit (non poussé) | `git commit --amend` |
| défaire un commit **déjà poussé** | `git revert <hash>` (ajoute un commit inverse) |
| reculer en effaçant (local) | `git reset --hard <hash>` — **destructif** |
| commit « perdu » | `git reflog`, puis `git switch -c sauvetage <hash>` |

Règle: ne jamais réécrire (`reset`, `--amend`, `rebase`, `push --force`) un historique que d'autres ont récupéré.

### `.gitignore` n'enlève rien

Il ne s'applique qu'aux fichiers **non suivis**. Un fichier déjà commité reste suivi:

```bash
git ls-files | grep secret_key           # suivi ?
git rm --cached .secret_key              # arrête le suivi, garde le fichier
git commit -m "Retire .secret_key du suivi"
git check-ignore -v .secret_key          # le .gitignore s'applique maintenant
```

> [!warning] Un secret commité est compromis
> `git rm --cached` n'efface **pas** l'historique (`git log --all -- .secret_key` le retrouve). La seule vraie réparation est de **changer le secret** (clé Django: la supprimer, elle est régénérée; mot de passe: le changer). Réécrire l'historique (`git filter-repo`) ne protège pas contre des copies déjà faites. Principe: **le code est versionné, les données et secrets non**.

Garde-fou testé (`td2_avant_push.sh`): boucle sur `.env .secret_key db.sqlite3` avec `git ls-files --error-unmatch -- "$f"` et refuse de pousser si l'un est suivi; utilisable comme hook `pre-push`.

## 3. Projet « Bibliothèque »: code avec historique, articles sans historique

**Besoin**: un seul dépôt, le code garde tout l'historique, le dossier `articles/` n'est publié qu'en **dernière version**, consultable et modifiable en ligne.

**Difficulté**: dans une branche, chaque commit contient l'état complet et l'historique est une chaîne; il n'existe pas d'option « suivre mais oublier ». Quatre solutions:

| | Solution | Limite |
|---|---|---|
| A | `.gitignore` seul | articles absents de GitHub |
| B | Git LFS | **garde** l'historique; quotas |
| C | dépôt séparé publié en 1 commit | deux dépôts, deux adresses |
| D | **branche orpheline + worktree** | technique; `push --force` |

**D**: une *branche orpheline* (`git checkout --orphan`) n'a pas de parent; un *worktree* (`git worktree add dir branche`) est un second dossier de travail du même dépôt. `articles/` est le worktree de la branche `articles`; `main` ignore `/articles/`.

Publication (`publish_articles.sh`): `git add -A` (ajouts, modifs, suppressions) → `git write-tree` (arbre) → `git commit-tree "$TREE" -m msg` **sans `-p`** (commit sans parent) → `update-ref` → `push --force` (nécessaire: le nouveau commit n'est pas descendant de l'ancien).

**Garde-fou** (essentiel): avant le `--force`, comparer `git ls-remote origin refs/heads/articles` à la dernière valeur connue localement; si elles diffèrent (modification faite sur le site GitHub), refuser (`FORCE=1` pour passer outre), et proposer `pull_articles.sh` (`fetch` + `reset --hard origin/articles`, qui **écrase** le local non publié).

> [!success]- Test rejoué (dépôt distant nu local)
> Deux publications successives (version 2 avec modification) → `git rev-list --count articles` = **1** sur le distant, `main` inchangé, `git status` de `main` ne mentionne jamais `articles/`. Un second clone + `init_articles.sh` récupère les articles. Une modification poussée depuis le « clone 2 » fait **refuser** la publication du clone 1 (code 1); après `biblio.sh pull`, la publication réussit et le distant a toujours 1 commit.

> [!info]- Limites honnêtes
> « Sans historique » ≠ « effacé »: le *reflog* local garde les anciens commits (`PURGE_LOCAL=1` fait `reflog expire` + `gc --prune=now`); GitHub peut conserver des objets orphelins atteignables par leur hash. **Ne pas publier de document confidentiel** sur un dépôt public. GitHub refuse les fichiers > 100 Mo (avertit dès 50 Mo). Un clone complet télécharge aussi la branche `articles`. Pas de fusion automatique de modifications concurrentes (c'est le prix de l'absence d'historique).

### L'outil `biblio.sh`

Commandes `add | list | search | stats | publish | pull` aiguillées par `case "$commande" in … esac` après `shift`. Éléments à retenir: `slugify` (minuscules, accents retirés, tout non alphanumérique → `-`), `search` = noms (`find -iname`) + contenu (`grep -rIil`), `die` sur `stderr` avec code 1.

> [!question]- Piste de l'auteur: pourquoi `sed -E` plutôt que `iconv//TRANSLIT`?
> `iconv -f UTF-8 -t ASCII//TRANSLIT` dépend de la **locale**: en locale `C` (cron, systemd), « Étude » devient `?tude`; avec `C.UTF-8` on obtient `Etude`. Le `sed -E` à alternatives (`(é|è|ê)` → `e`) donne le même résultat partout. Vérifié.

## 4. Flux de déploiement type (Mac → GitHub → Raspberry)

Le développement pousse sur `main`; le serveur fait `fetch` puis met à jour, **après** avoir sauvegardé la base (`date +%Y%m%d_%H%M%S`) et vérifié que `db.sqlite3` et `media/` ne sont pas dans Git (`git ls-tree -r origin/main --name-only | grep -qE '^(db\.sqlite3|media/)'`). Voir [[Dev 02 Web HTML CSS JS Django]] pour la pile (gunicorn, nginx, systemd).

## Voir aussi

- [[Dev 02 Web HTML CSS JS Django]], [[Dev 03 SQL]] (`biblio_db.py scan` relie `articles/` à la base)
- [[Calcul 03 Julia C++ et performance]] (Makefile, cron, hook `pre-commit` qui lance les tests, CI GitHub Actions)
- [[Calcul 01 Flottants et Python scientifique]] (`venv`, `requirements.txt`, reproductibilité)
- [[00 Index]]

> [!warning]- Erreurs corrigées dans les sources
> 1. **`slug()` casse les fichiers sans extension** (`biblio.sh`): `"README"` → `readme.README` car `${1##*.}` renvoie le nom entier quand il n'y a pas de point. Testé. Correctif: `[[ "$1" == *.* ]] && printf '%s.%s' "$(slugify "${1%.*}")" "${1##*.}" || slugify "$1"`. Les extensions majuscules sont aussi conservées (`.PDF`): ajouter `| tr A-Z a-z` si on veut uniformiser.
> 2. **Scripts sans bit exécutable** dans l'archive (`Permission denied` au premier lancement): `chmod +x scripts/*.sh` (Git mémorise ce bit: `git update-index --chmod=+x`).
> 3. **`iconv` en locale `C`**: le texte dit « Étude » → « tude »; mesuré: `?tude`. Conclusion (dépendance à la locale) correcte, détail faux.
> 4. **`td1_compte.sh`**: un fichier caché sans autre point (`.hidden`) est classé dans l'extension `hidden`; à traiter si les dotfiles comptent.
> 5. **`set -euo pipefail` présenté comme protection générale**: nuance ajoutée (liste `&&`, `if`, `local x=$(…)`).
> 6. **TD3 exercice 6** (variante C): `git add -A && git commit --amend -m snap || git commit -m snap` est ambigu en précédence (`a && b || c`); correct ici car `--amend` échoue sur un dépôt vide, mais fragile. Préférer un test explicite.
> 7. **Chaîne « le secret est réparé par `git rm --cached` »**: les sources le précisent bien, rappelé ici car c'est le contresens le plus fréquent (l'historique garde la clé).
