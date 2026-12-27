---
title: Dev 03 SQL
tags: [dev, sql, sqlite, bases-de-donnees]
---

# SQL (SQLite)

> [!abstract] En bref
> SQL interroge des **tables** (relations) reliées par clés primaires/étrangères. On retient: modèle relationnel et table de liaison pour N–N; ordre logique d'évaluation d'un `SELECT`; `NULL` (logique à trois valeurs); jointures (`INNER`, `LEFT`), `GROUP BY/HAVING`, sous-requêtes, CTE, fonctions de fenêtre; contraintes, index, vues, triggers, FTS5; injection SQL et paramètres liés. Les 25 requêtes du projet « bibliographie » et les corrigés du TD8 ont été **rejoués** (SQLite 3.53, base en mémoire); toutes les sorties citées ci-dessous en viennent.

Liens: [[Dev 02 Web HTML CSS JS Django]] (l'ORM génère ce SQL), [[Dev 01 Bash et Git]] (les fichiers vivent dans `articles/`, les métadonnées ici), [[Calcul 01 Flottants et Python scientifique]] (pandas fait la même chose en mémoire).

## 1. Modèle relationnel

- **Table** = lignes × colonnes typées; **clé primaire** identifie une ligne; **clé étrangère** pointe vers une clé primaire d'une autre table (relier sans dupliquer).
- 1–N: clé étrangère du côté « N » (`lecture.article_id`). **N–N**: *table de liaison* (`article_auteur(article_id, auteur_id, rang)`, clé primaire composée). N–N d'une table avec elle-même: `citation(citant_id, cite_id)` avec `CHECK (citant_id <> cite_id)`.
- Règle d'or: **une information, un seul endroit** (jamais « Durand, Petit » dans une cellule).

Schéma du projet: `auteur`, `article` (titre, année, doi UNIQUE, statut ∈ {a_lire, en_cours, lu}, note 1–5), `article_auteur`, `mot_cle`, `article_mot_cle`, `citation`, `lecture`.

### Particularités SQLite

| Point | Conséquence |
|---|---|
| un seul fichier, pas de serveur | idéal prototype/Raspberry; peu d'écritures concurrentes |
| clés étrangères **non vérifiées par défaut** | `PRAGMA foreign_keys = ON;` **à chaque connexion** (Django le fait, un script Python non) |
| typage souple | une colonne `INTEGER` accepte du texte non numérique → utiliser `CHECK` |
| pas de type date | texte ISO `'2026-08-15 14:30:00'` (se trie correctement) |
| `INTEGER PRIMARY KEY` | alias du `rowid`, auto-attribué (`max+1`), **sans** `AUTOINCREMENT` un id supprimé en bout de table peut être **réattribué** (testé: après suppression de l'id 2, la ligne suivante reçoit 2) |
| `UNIQUE` et `NULL` | plusieurs `NULL` permis: `UNIQUE(nom, prenom)` n'empêche pas deux « Durand, NULL » (testé) |

## 2. Lire une requête: ordre logique

Écrit: `SELECT … FROM … WHERE … GROUP BY … HAVING … ORDER BY … LIMIT`.
Évalué: `FROM/JOIN` → `WHERE` → `GROUP BY` → agrégats → `HAVING` → `SELECT` (alias) → `ORDER BY` → `LIMIT/OFFSET`. D'où: `WHERE` filtre **avant** regroupement, `HAVING` **après**; un agrégat est interdit dans `WHERE`.

```sql
SELECT titre, annee FROM article WHERE statut='lu' AND annee>=2017 ORDER BY annee DESC;
SELECT id, titre FROM article WHERE doi IS NULL;        -- NULL: IS NULL, jamais "= NULL"
SELECT COUNT(*) AS nb, COUNT(note) AS nb_notes, ROUND(AVG(note),2) AS moy FROM article;
```

Résultat vérifié: `8 | 4 | 4.0`. `COUNT(*)` compte les lignes (8), `COUNT(col)` et `AVG` **ignorent `NULL`**: la moyenne 4,0 porte sur les 4 articles notés (4+5+3+4)/4.

### Jointures

| | |
|---|---|
| `JOIN` / `INNER JOIN` | lignes avec correspondance des deux côtés |
| `LEFT JOIN` | toutes les lignes de gauche; colonnes de droite à `NULL` sinon |

```sql
-- premier auteur de chaque article
SELECT a.titre, au.prenom||' '||au.nom AS premier_auteur
FROM article a JOIN article_auteur aa ON aa.article_id=a.id AND aa.rang=1
               JOIN auteur au ON au.id=aa.auteur_id;
-- ce qui MANQUE: articles jamais lus
SELECT a.id, a.titre FROM article a LEFT JOIN lecture l ON l.article_id=a.id WHERE l.id IS NULL;   -- ids 4 et 7
```

> [!warning] Où mettre la condition d'un `LEFT JOIN`
> Un filtre sur la table **de droite** placé dans le `WHERE` supprime les lignes `NULL` et transforme le `LEFT JOIN` en `JOIN`. Pour « chaque auteur et ses articles *lus* (les auteurs sans article lu doivent apparaître) »: `LEFT JOIN article a ON a.id=aa.article_id AND a.statut='lu'` (condition dans le `ON`). Sortie vérifiée: Durand 3 (moy. 4,33), Fabre 1, Lopez 1, Moreau 2, Petit 2, **Garnier 0 (NULL)**.

### Regrouper

```sql
SELECT au.nom, COUNT(*) AS n FROM auteur au JOIN article_auteur aa ON aa.auteur_id=au.id
GROUP BY au.id HAVING COUNT(*)>=3 ORDER BY n DESC;     -- Durand 4, Petit 4, Moreau 3, Garnier 3
```

`GROUP BY au.id` en sélectionnant `au.nom` est accepté par SQLite (colonne fonctionnellement dépendante); d'autres moteurs exigent `GROUP BY au.id, au.nom`. `group_concat(x, ', ')` met les valeurs d'un groupe sur une ligne.

**Intersection** (« les deux mots-clés ») : `WHERE m.libelle IN ('capteurs','mesure') GROUP BY a.id HAVING COUNT(DISTINCT m.id)=2` (un seul article: « Optimisation de capteurs… »); `>=1` donne le « ou ».

### Sous-requêtes, CTE, fenêtres

```sql
-- articles cités plus que la moyenne (2 résultats, 3 citations chacun)
WHERE nb.n_citations > (SELECT AVG(n) FROM (SELECT COUNT(*) AS n FROM citation GROUP BY cite_id))
-- classement avec ex aequo
RANK() OVER (ORDER BY COUNT(c.citant_id) DESC)          -- rangs 1,1,3,3,3,6,6,6
-- cumul
SUM(minutes) OVER (ORDER BY date_lecture, id)           -- 45,135,155,185,225,285,360,385
WITH ses_articles AS (SELECT …) SELECT DISTINCT … WHERE article_id IN (SELECT article_id FROM ses_articles)
```

`RANK` laisse des trous après les ex æquo, `DENSE_RANK` non. La « moyenne » 1,8 de la sous-requête porte sur les **articles cités** (9 citations / 5 articles), pas sur les 8: pour la moyenne sur tous, compter les zéros (`LEFT JOIN`). Une fenêtre peut porter sur un agrégat: `SUM(SUM(minutes)) OVER (ORDER BY mois)` (cumul mensuel: 135, 225, 360, 385).

## 3. Écrire, protéger, accélérer

```sql
INSERT INTO article (titre, annee, statut) VALUES ('…', 2026, 'a_lire');
UPDATE article SET note=5, statut='lu' WHERE id=3;     -- SANS WHERE: toute la table
BEGIN; UPDATE …; INSERT …; COMMIT;                      -- ou ROLLBACK: tout ou rien
```

Habitude de sécurité: écrire d'abord le `SELECT` avec le même `WHERE`, vérifier, puis le transformer en `UPDATE/DELETE` dans une transaction.

Contraintes: `NOT NULL`, `UNIQUE`, `CHECK`, `DEFAULT`, `REFERENCES … ON DELETE CASCADE` (suppression en cascade; **requiert** `foreign_keys=ON`). **Index**: accélèrent filtres/jointures au prix d'espace et d'écritures plus lentes. `EXPLAIN QUERY PLAN SELECT titre FROM article WHERE annee=2020` donne `SEARCH article USING INDEX idx_article_annee (annee=?)` (sans index: `SCAN article` = lecture complète).

### Vues, triggers, FTS5

- **Vue**: requête enregistrée, utilisée comme une table (`CREATE VIEW v_article_complet AS …`).
- **Trigger**: règle automatique et **invisible** pour le code appelant. Exemple vérifié: insérer une lecture de l'article 4 (`a_lire`) le passe à `en_cours`.
- **FTS5**: `CREATE VIRTUAL TABLE article_fts USING fts5(titre, resume, content='article', content_rowid='id')`; `MATCH 'capteurs' ORDER BY rank` (articles 2 et 5). Avec `content='article'` (contenu externe) l'index est une copie qui ne suit **pas** automatiquement les changements.

> [!example]- Trigger de validation vs `CHECK` (TD8.5, rejoué)
> ```sql
> CREATE TRIGGER trg_note_valide BEFORE UPDATE OF note ON article
> WHEN NEW.note IS NOT NULL AND (NEW.note<1 OR NEW.note>5)
> BEGIN SELECT RAISE(ABORT,'note hors de 1-5 (trigger)'); END;
> UPDATE article SET note=9 WHERE id=1;   -- message du TRIGGER (BEFORE, avant le CHECK)
> ```
> Un `BEFORE UPDATE` ne couvre pas les `INSERT`: sur `INSERT … note=9`, seul le `CHECK` répond (« CHECK constraint failed »). Le `CHECK` est donc la protection de base, le trigger un complément (message sur mesure, règles inter-tables).

## 4. SQL depuis Python

```python
db = sqlite3.connect("biblio.db"); db.execute("PRAGMA foreign_keys = ON")   # à chaque connexion
with db:                                  # transaction: COMMIT si OK, ROLLBACK si exception
    db.execute("UPDATE article SET note=? WHERE id=?", (4, 3))
```

> [!warning] Injection SQL
> Jamais `f"… WHERE t='{x}'"` avec une valeur externe. Avec `x = "zzz' OR '1'='1"`, la version f-string renvoie la ligne secrète; la version `execute("… WHERE t=?", (x,))` renvoie une liste vide: la valeur est traitée comme **donnée**, jamais comme code. Valable pour les valeurs, pas pour les noms de tables/colonnes (à valider contre une liste blanche).

`db.create_function("haversine", 4, f)` « prête » une fonction Python à SQL. Les distances entre points consécutifs s'obtiennent par fenêtre `LAG(latitude) OVER (ORDER BY date_taken)`.

## 5. ORM Django ↔ SQL

| ORM | SQL |
|---|---|
| `.filter(etape="hossegor")` | `WHERE etape='hossegor'` |
| `.filter(Q(a__icontains=x)\|Q(b__icontains=x))` | `WHERE a LIKE '%x%' OR b LIKE '%x%'` |
| `.order_by("-date_upload")` | `ORDER BY date_upload DESC` |
| `Paginator(qs,24).get_page(2)` | `LIMIT 24 OFFSET 24` |
| `.values_list("type").annotate(n=Count("id"))` | `SELECT type, COUNT(id) … GROUP BY type` |

Flux unifié photos + notes, paginé **par la base**: `SELECT 'photo', id, auteur, COALESCE(date_taken,date_upload) AS d FROM carnet_photo UNION ALL SELECT 'note', … ORDER BY d DESC LIMIT 24 OFFSET 0`. Règle: laisser la base filtrer, trier, compter, regrouper, paginer avant d'envoyer 10 000 lignes pour en afficher 24. Pour des ex æquo sur `d`, ajouter une clé de départage dans l'`ORDER BY` (sinon la pagination par `OFFSET` peut dupliquer/omettre des lignes entre deux pages).

## Voir aussi

- [[Dev 02 Web HTML CSS JS Django]] (modèles, migrations, `print(qs.query)`), [[Dev 01 Bash et Git]]
- [[Calcul 01 Flottants et Python scientifique]] (pandas: `groupby`, `merge`, `pivot_table` ≈ `GROUP BY`, `JOIN`)
- [[IA 02 Optimisation et regression]] (régression sur données tabulaires)
- [[00 Index]]

> [!warning]- Erreurs corrigées dans les sources
> 1. **`04_kosta_requetes.py` requête 5** : `COUNT(*) AS segments` donne 53, mais 53 points ordonnés ne forment que **52 segments** (la première ligne a `LAG = NULL`, sa distance est `NULL`, ignorée par `SUM` mais comptée par `COUNT(*)`). Utiliser `COUNT(plat)` pour compter les segments.
> 2. **« `id INTEGER PRIMARY KEY` -- auto-incrémenté »** (`01_schema.sql`): imprécis. C'est l'alias du `rowid`; sans `AUTOINCREMENT` un identifiant supprimé en fin de table peut être réutilisé (testé). Ajouter `AUTOINCREMENT` si l'on veut des identifiants jamais réutilisés (au prix d'une table interne).
> 3. **`UNIQUE (nom, prenom)`** : `prenom` pouvant être `NULL`, l'unicité n'est pas garantie pour ces lignes (testé: deux `('D', NULL)` acceptés). Mettre `NOT NULL DEFAULT ''` ou un index partiel.
> 4. **TD8.5 (trigger vs `CHECK`)** : le corrigé ne dit pas que le trigger `BEFORE UPDATE OF note` ne protège pas les `INSERT` (testé: seul le `CHECK` répond). Précisé.
> 5. **« SQLite n'a pas de trigonométrie garantie »**: la formulation est prudente mais datée; les fonctions mathématiques (`sin`, `cos`, `atan2`…) sont disponibles quand SQLite est compilé avec `SQLITE_ENABLE_MATH_FUNCTIONS` (cas de la version testée, `sin(1.0)` fonctionne). Prêter `haversine` reste la solution portable.
> 6. **FTS5 « il faudrait des triggers de synchronisation »** : pour une table à contenu externe, la suppression/mise à jour passe par la commande spéciale `INSERT INTO article_fts(article_fts, rowid, …) VALUES('delete', …)`, pas par un simple `DELETE`. Non rejoué.
> 7. **Tri `UNION ALL … ORDER BY d DESC LIMIT … OFFSET`** : sans clé de départage, ordre non déterministe entre ex æquo (voir §5).
> 8. Toutes les sorties chiffrées du chapitre (rangs, moyennes, listes d'articles, plan d'exécution, corrigés TD8 1–5, 8) ont été **retrouvées à l'identique** par `run_sql.py` et `run_corriges.py`.
