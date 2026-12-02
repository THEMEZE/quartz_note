
#!/usr/bin/env bash
set -Eeuo pipefail

echo "========================================"
echo "  MIGRATION QUARTZ 5 → 5.4.2"
echo "========================================"

# 1. Vérifications
if [ ! -f quartz.config.yaml ] || [ ! -f package.json ]; then
  echo "ERREUR : lance ce script depuis la racine de quartz_note."
  exit 1
fi

if ! command -v git >/dev/null 2>&1; then
  echo "ERREUR : Git est nécessaire."
  exit 1
fi

NODE_MAJOR=$(node -p "process.versions.node.split('.')[0]")

if [ "$NODE_MAJOR" -lt 22 ]; then
  echo "ERREUR : Quartz récent nécessite Node.js 22 ou supérieur."
  echo "Version actuelle : $(node -v)"
  exit 1
fi

if [ -n "$(git status --porcelain)" ]; then
  echo "ERREUR : ton dépôt contient des modifications non enregistrées."
  echo "Fais un commit ou un git stash avant de continuer."
  git status --short
  exit 1
fi

# 2. Branche de sauvegarde
BRANCH="chore/quartz-migration-$(date +%Y%m%d-%H%M%S)"
git switch -c "$BRANCH"

echo "Branche de sauvegarde : $BRANCH"

# 3. Sauvegarde de la configuration
cp quartz.config.yaml "/tmp/quartz-config-backup.yaml"

# 4. Mise à jour de Quartz
echo ">>> Mise à jour de Quartz..."
npx quartz upgrade

echo "Version installée :"
npx quartz --version

# 5. Suppression de l'ancien plugin
if grep -q "saberzero1/quartz-themes" quartz.config.yaml; then
  echo ">>> Suppression de l'ancien quartz-themes..."
  npx quartz plugin remove quartz-themes
fi

# Nettoyage des clones incomplets
rm -rf .quartz/plugins/quartz-themes
rm -rf .quartz/plugins/quartz-themes.__tmp__

# 6. Installation du nouveau plugin de thèmes
echo ">>> Activation de @quartz-themes/core..."

if ! npx quartz plugin enable @quartz-themes/core; then
  npx quartz plugin add @quartz-themes/core
fi

# 7. Configuration Tokyo Night
echo ">>> Configuration Tokyo Night..."

npx quartz plugin config @quartz-themes/core \
  --set theme=tokyo-night

npx quartz plugin config @quartz-themes/core \
  --set mode=both

# 8. Installation séquentielle des plugins
echo ">>> Installation des plugins..."

npx quartz plugin install --from-config --concurrency 1

# 9. Diagnostic des plugins
echo ">>> Diagnostic..."

npx quartz plugin doctor

# 10. Compilation
echo ">>> Construction du site..."

npx quartz build --concurrency 1

# 11. Résumé
echo ""
echo "========================================"
echo "  MIGRATION TERMINÉE"
echo "========================================"

npx quartz --version

echo ""
echo "Branche : $BRANCH"
echo "Configuration sauvegardée : /tmp/quartz-config-backup.yaml"

echo ""
echo "Modifications Git :"
git status --short

echo ""
echo "Pour visualiser le site :"
echo "npx quartz build --serve"

echo ""
echo "Vérifie le site avant de pousser tes modifications."

