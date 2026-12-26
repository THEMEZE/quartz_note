---
title: Dev 02 Web HTML CSS JS Django
tags: [dev, web, html, css, javascript, django]
---

# Web: HTML, CSS, JavaScript, Django

> [!abstract] En bref
> Trois couches côté navigateur (HTML = structure → arbre DOM; CSS = apparence par règles + cascade; JS = comportement, manipule le DOM, dialogue en JSON avec le serveur) et un serveur Django (schéma MVT: URL → vue → modèle/gabarit). Fil conducteur: l'application « KOSTA » (galerie, carte, suivi GPS) et ses versions minimales `mini_kosta` / `kosta_mini`. Points durs: échappement (XSS), CSRF, pagination **en base**, cohérence des dates. `node test_lib.js` a été rejoué; le squelette Django n'a **pas** pu être exécuté ici (Django absent): non vérifié.

Voir [[Dev 01 Bash et Git]] (déploiement, secrets, `.gitignore`) et [[Dev 03 SQL]] (le SQL derrière l'ORM). Pour la partie « calcul de distance » (haversine), voir [[Calcul 01 Flottants et Python scientifique]].

## 1. HTML

Le navigateur parse le fichier et construit l'arbre **DOM** (`html` → `head`, `body` → `header`, `nav`, `main`, `footer`…).

| Rôle | Balises |
|---|---|
| structure sémantique | `header nav main section article footer` |
| texte | `h1–h6` (un `h1`), `p strong em ul ol li` |
| liens/médias | `a[href]`, `img[src][alt]`, `video`, `audio` |
| formulaires | `form label input select textarea button` |
| neutres | `div` (bloc), `span` (ligne): seulement si rien de sémantique ne convient |

Indispensables dans `head`: `<!doctype html>`, `<html lang="fr">`, `<meta charset="UTF-8">`, `<meta name="viewport" content="width=device-width, initial-scale=1">` (sans elle le mobile affiche en « zoom arrière »).

- `label for="x"` ↔ `id="x"`: clic sur le texte active le champ, annonce par lecteur d'écran.
- `<button>` dans un `<form>` est `type="submit"` par défaut: mettre `type="button"` pour un simple bouton.
- `data-type="photo"` → `element.dataset.type` en JS. `aria-label` pour un bouton icône. `alt=""` pour une image décorative.
- Script: `<script src defer>` (exécuté après parsage, ordre conservé). Placer le script en fin de `body` marche aussi, mais `defer` est la forme moderne.

### Gabarits Django (HTML + deux syntaxes)

`{{ variable }}`, `{% if %}`, `{% for %}`, `{% url 'nom' %}`, `{% static 'css/x.css' %}`, `{% extends "base.html" %}`, `{% block content %}…{% endblock %}`. Une page fille remplit les blocs de `base.html` (en-tête, navigation, scripts). Le serveur **donne** les URL au JS: `window.SOUVENIRS_URL = "{% url 'souvenirs_data' %}"` (le JS ne connaît pas les routes).

## 2. CSS

Règle = sélecteur + déclarations. Sélecteurs: balise, `.classe`, `#id`, `a b` (descendant), `a > b` (enfant), `:hover`, `:focus-visible`, `[attr="x"]`.

**Cascade**: à origine égale, la règle la plus **spécifique** gagne (`#id` > `.classe` > balise), puis la plus tardive. Débogage: *Inspecter* dans le navigateur.

**Modèle de boîte**: contenu, `padding`, `border`, `margin`. Avec `box-sizing: border-box`, `width` inclut padding **et** bordure (pas la marge).

| Mise en page | Quand |
|---|---|
| Flexbox | 1 dimension (barre de navigation, alignement) |
| Grid | 2 dimensions (galerie, tableau de bord) |

```css
.grid { display:grid; grid-template-columns:repeat(auto-fit, minmax(220px,1fr)); gap:1rem; }
```

Galerie responsive **sans media query**. Nuance `auto-fill` vs `auto-fit`: avec peu d'éléments, `auto-fill` garde des colonnes vides (les cartes gardent leur largeur), `auto-fit` les replie (les cartes s'étirent).

**Variables CSS et thème sombre**: déclarer les couleurs sur `:root` (`--fond`, `--accent`…), les utiliser par `var(--fond)`; le thème sombre redéfinit **seulement** les variables sous `:root[data-theme="dark"]`, activé quand le JS pose `data-theme="dark"` sur `<html>`. Changer l'identité visuelle d'un client = changer quelques variables (injectées depuis la base par un `<style>` dans le gabarit).

**Responsive**: `@media (max-width:600px){…}`; respecter `@media (prefers-reduced-motion: reduce)`. Unités: `rem`, `%`, `vw/vh`; `px` pour les détails fins. Animer `transform` et `opacity` (propriétés les plus fluides); `@keyframes` + `animation`.

> [!tip]- Mobile-first
> Le conseil « écris d'abord pour le téléphone » se traduit par des media queries **`min-width`** qui *ajoutent* des règles pour les grands écrans. L'exemple du cours utilise `max-width` (desktop-first): les deux marchent, mais ne pas mélanger.

## 3. JavaScript (navigateur)

```js
const x = 1; let n = 0;                       // jamais var
items.map(f); items.filter(f); items.find(f); items.reduce((s,x)=>s+x, 0);
const {auteur, etape} = photo;  `${auteur} à ${etape}`;  photo?.lieu?.nom ?? "inconnu";
```

> [!warning] Égalité et « faux »
> Utiliser `===`. Sont « faux » dans un `if`: `0 "" null undefined NaN false`. Pour un nombre éventuellement nul: `x != null` (pas `if (x)`).

**DOM**: `getElementById`, `querySelectorAll`, `createElement`, `append`, `classList.toggle`, `dataset`, `addEventListener`. Écrire du texte venant des données avec `textContent` (échappé automatiquement).

### XSS et échappement

N'insérer **jamais** des données utilisateur/serveur par `innerHTML` sans échapper. Fonction minimale à appliquer à chaque `${…}` issu des données:

```js
const esc = (t) => String(t ?? "").replace(/&/g,"&amp;").replace(/</g,"&lt;")
                                   .replace(/>/g,"&gt;").replace(/"/g,"&quot;");
```

Les guillemets doivent être échappés dès que la valeur finit dans un **attribut** (`title="${esc(x)}"`). Dans l'application étudiée, un module échappait correctement (`renderMiniText`) mais un autre injectait `auteur`, `etape`, `location_label` bruts dans des gabarits `innerHTML` (texte libre → injection de HTML chez tous les autres utilisateurs).

### Asynchrone

```js
async function charger() {
  try {
    const r = await fetch("data.json");
    if (!r.ok) throw new Error("HTTP " + r.status);   // fetch NE lève PAS d'erreur sur 404/500
    afficher((await r.json()).photos);
  } catch (e) { console.error(e); }                   // réseau coupé, JSON invalide…
}
```

`fetch` ne rejette que sur erreur réseau; toujours tester `r.ok`. Ouvrir `index.html` en `file://` fait échouer `fetch` (politique de sécurité): servir par `python3 -m http.server`.

**CSRF** (Django): un `POST` exige le jeton, en en-tête `X-CSRFToken` (lu dans le cookie `csrftoken` ou un champ caché). Avec `FormData`, **ne pas** fixer `Content-Type` à la main (le navigateur ajoute le `boundary`). `XMLHttpRequest` reste utile pour la **barre de progression d'envoi** (`upload.onprogress`), que `fetch` ne fournit pas.

`localStorage` (clé/valeur persistante, à envelopper dans `try/catch`), `setInterval` (ping GPS toutes les 10 s), `navigator.geolocation`.

### Logique pure vs interface

Séparer des fonctions **sans DOM** (`lib.js`: `levenshtein`, `haversineKm`, `filterItems`, `paginate`, `totalKm`, `tripStats`) de l'interface; elles se testent avec Node (`node test_lib.js`, exécuté: tous les tests passent, `{"souvenirs":18,"etapes":6,"jours":3,"km":39}`). Le module s'exporte pour Node et le navigateur par `if (typeof module !== "undefined" && module.exports)`.

> [!success]- Vérifications numériques (rejouées)
> Haversine (rayon 6371 km) Bayonne (43.4929, −1.4748) → Biarritz (43.4832, −1.5586): **6,846 km** (le cours dit ≈ 6,8: juste). `levenshtein("biaritz","biarritz") = 1`. Filtre par date `2026-08-15` sur `data.json`: **6 éléments sur 18** (valeur du corrigé: juste).

## 4. Django

**MVT**: `urls.py` (quelle vue ?) → `views.py` (logique) → `models.py` (↔ SQL) et/ou *template* (HTML) ou `JsonResponse` pour une API.

| Fichier | Rôle |
|---|---|
| `manage.py` | commandes (`runserver`, `migrate`, `makemigrations`, `dbshell`, `test`) |
| `config/settings.py` | configuration (`INSTALLED_APPS`, `DATABASES`, `ALLOWED_HOSTS`…) |
| `app/models.py` | classes ↔ tables (`carnet_souvenir`…) |
| `app/views.py`, `urls.py` | vues, routes nommées |
| `templates/`, `static/`, `media/` | gabarits; code livré; fichiers envoyés (hors Git) |

**Projet** = configuration; **application** = brique fonctionnelle déclarée dans `INSTALLED_APPS`.

**Réglages**: secrets et `DEBUG` viennent de l'**environnement** (`os.environ`), jamais du dépôt; `DEBUG` par défaut à `false` hors poste de dev; `SECRET_KEY` auto-générée dans un fichier non versionné; derrière nginx/Cloudflare: `USE_X_FORWARDED_HOST`, `SECURE_PROXY_SSL_HEADER`.

> [!info]- `ALLOWED_HOSTS` et l'erreur 400 (jokers de domaine)
> Dans `ALLOWED_HOSTS` le joker de sous-domaines s'écrit `.example.com` (point en tête) ou `"*"`; `*.example.com` n'y est **pas** reconnu → `DisallowedHost` → réponse **400**. Dans `CSRF_TRUSTED_ORIGINS`, la forme `https://*.example.com` est au contraire valide. Cause réelle d'un tunnel Cloudflare à adresse aléatoire qui renvoie 400.

### Modèles et motifs

Un modèle = une table; `makemigrations` (compare `models.py` à l'état connu, écrit un fichier) puis `migrate` (applique). Ne jamais éditer une migration déjà appliquée en production; oublier `migrate` donne une *table manquante*.

Motifs utiles: **singleton** (`save()` force `pk=1`, `get_solo()` = `get_or_create(pk=1)`); surcharge de `save()` (jeton de suppression, miniature); propriété calculée `effective_date = date_taken or date_upload` (en SQL: `COALESCE`); machine à états (`active → ended → converted/discarded`); `JSONField` (tracé GPS); détection de doublons (`content_hash`; hash perceptuel `phash` + distance de Hamming); `timeout` sur tout service externe; une seule vraie clé étrangère, les autres liens par `group_id` (UUID).

### Vues, décorateurs, API JSON

```python
@csrf_protect      # exécuté en 1er (décorateur le plus externe)
@require_POST      # puis
@json_safe         # puis, au plus près de la vue
def upload_ajax(request): ...
```

`json_safe` = `try/except` qui journalise (`logger.exception`) et renvoie un **JSON 500** au lieu d'une page HTML (sinon `response.json()` plante: « Unexpected token '<' »). Un appel AJAX non connecté doit recevoir un **JSON 401**, pas une redirection HTML.

Filtrage ORM: `Photo.objects.filter(etape="x").filter(auteur__iexact="Sam")`; `__icontains`, `__date`, `__hour`; `Q(a)|Q(b)`; `Paginator(qs, 24).get_page(n)` ⇒ `LIMIT 24 OFFSET 24` pour la page 2 (+ un `COUNT(*)` pour le total). `print(qs.query)` montre le SQL.

> [!tip] Principe de performance
> Filtrer, trier, compter et **paginer en base** avant de renvoyer à Python/navigateur. Défaut courant: charger tous les résultats, trier en Python, découper (`items[start:end]`). Voir [[Dev 03 SQL]] (`UNION ALL … ORDER BY … LIMIT … OFFSET`).

### Context processor, statique, déploiement

Un *context processor* ajoute des variables à **tous** les gabarits. `static/` (livré avec le code) vs `media/` (envois, hors Git); en production nginx les sert directement.

Chaîne de production: visiteur → (page de redirection GitHub Pages) → tunnel Cloudflare → **nginx** (statique, `client_max_body_size`) → **gunicorn** (service `systemd`, socket Unix; `python -m gunicorn` plus robuste que le binaire: erreur `203/EXEC`) → Django → `db.sqlite3` + `media/`. Éviter les chemins codés en dur dans `deploy/`: les générer depuis des variables.

### Feuille de route pour refaire l'application (12 étapes, un commit chacune)

1 venv + `startproject`/`startapp`; 2 modèle + admin; 3 vue + gabarit de base; 4 statique + thème; 5 API JSON filtrée/paginée **en base**; 6 `galerie.js` (`fetch`, rendu, « charger la suite »); 7 singleton de réglages + context processor; 8 envoi de fichiers (CSRF, validation taille/type, Pillow); 9 `json_safe` + accès par session (401); 10 carte Leaflet + `markercluster` (rayon de regroupement décroissant avec le zoom); 11 suivi GPS (`setInterval`, ping, session → trajet); 12 déploiement (gunicorn, nginx, systemd, `.env`).

> [!example]- Test Django à écrire (non exécuté ici)
> ```python
> class DistanceTest(TestCase):
>     def test_bayonne_biarritz(self):
>         self.assertAlmostEqual(haversine_km(43.4929,-1.4748,43.4832,-1.5586), 6.85, delta=0.1)
> class ApiTest(TestCase):
>     def test_api(self):
>         Souvenir.objects.create(auteur="Alex", etape="hossegor", texte="t")
>         r = self.client.get(reverse("souvenirs_data"), {"etape": "hossegor"})
>         self.assertEqual(r.status_code, 200); self.assertEqual(len(r.json()["photos"]), 1)
> ```
> La valeur 6,85 est juste (calcul séparé: 6,8460 km).

## Voir aussi

- [[Dev 01 Bash et Git]], [[Dev 03 SQL]]
- [[Calcul 03 Julia C++ et performance]] (mêmes réflexes: mesurer avant d'optimiser, tests sur fonctions pures)
- [[00 Index]]

> [!warning]- Erreurs corrigées dans les sources
> 1. **« un texte contenant `<script>` s'exécute » (faille XSS par `innerHTML`)**: faux tel quel. Selon la spécification HTML, un `<script>` inséré via `innerHTML` **ne s'exécute pas**. Le danger réel est l'injection d'éléments avec gestionnaire d'événement (`<img src=x onerror=…>`), ou d'attributs (si `"` n'est pas échappé), ou l'usage de `document.write`/`eval`. La conclusion (échapper, préférer `textContent`) reste vraie. *Non rejoué dans un navigateur: argument de spécification.*
> 2. **`kosta_mini/views.py::souvenirs_data`** trie par `-date_taken, -id`, alors que `effective_date` (renvoyé dans le JSON) et le chapitre SQL utilisent `COALESCE(date_taken, date_upload)`. Les souvenirs sans `date_taken` partent donc **en fin de liste**. Reproduit en SQLite avec trois lignes: `ORDER BY dt DESC` → ids `3,1,2`; `ORDER BY COALESCE(dt,up) DESC` → `2,3,1`. Correctif Django: `qs.annotate(eff=Coalesce("date_taken","date_upload")).order_by("-eff","-id")`. *Non exécuté sous Django.*
> 3. **Numérotation des décorateurs** (`# 4. csrf_protect`, `# 3. require_POST`, `# 2. json_safe`): l'ordre d'exécution est inverse de ce que suggèrent les numéros. Le décorateur le plus externe (`csrf_protect`) s'exécute **en premier**.
> 4. **« `json_safe` garantit une réponse JSON »**: pas pour un échec CSRF, rejeté par `CsrfViewMiddleware` (403 HTML) avant la vue. Prévoir un `CSRF_FAILURE_VIEW` JSON pour les endpoints AJAX.
> 5. **« Écris d'abord pour le téléphone »** contredit les exemples `max-width` (desktop-first); voir encadré mobile-first. Le corrigé TD5 emploie `auto-fit`, le texte `auto-fill`: comportements différents avec peu d'éléments (voir §2).
> 6. **`role="banner"` sur `<header>`**: redondant (un `header` de premier niveau est déjà `banner`); sans gravité.
> 7. **Script en fin de `body` « pour que le HTML soit chargé »**: correct mais incomplet; `defer` est préférable.
> 8. **`dict(values_list("type").annotate(n=Count("id")))`** suppose que `Meta.ordering` n'interfère pas avec le `GROUP BY`: vrai depuis Django 3.1 (le tri par défaut n'affecte plus les requêtes agrégées). *Non exécuté.*
