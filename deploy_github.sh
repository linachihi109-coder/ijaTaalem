#!/bin/sh
# Usage : sh deploy_github.sh https://github.com/<utilisateur>/ijaTaalem.git
set -e
[ -z "$1" ] && echo "Donnez l'URL du dépôt GitHub" && exit 1
git init
git add .
git commit -m "Version initiale de ijaTaalem"
git branch -M main
git remote add origin "$1"
git push -u origin main
