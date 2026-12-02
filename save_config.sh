#!/usr/bin/env bash
set -Eeuo pipefail

DATE=$(date +%Y%m%d_%H%M%S)
BACKUP="$(pwd)/backup_quartz/$DATE"

mkdir -p "$BACKUP"

echo "=== SAUVEGARDE AVANT MIGRATION ==="

# Sauvegarde exacte de tous les fichiers suivis par Git
git archive --format=tar HEAD | tar -xf - -C "$BACKUP"

# Sauvegarde des modifications locales éventuelles
git diff HEAD > "$BACKUP/modifications_git.patch"

# Sauvegarde de la configuration de l'environnement
git status --short > "$BACKUP/git_status.txt"

# Sauvegarde des plugins Quartz téléchargés
if [ -d .quartz/plugins ]; then
  cp -R .quartz/plugins "$BACKUP/plugins_installes"
fi

echo ""
echo "Sauvegarde terminée."
echo "Dossier : $BACKUP"
echo ""
echo "Tu peux maintenant lancer la migration."


