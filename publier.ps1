# Envoie le dossier semis_nord_ouest_github vers le dépôt GitHub semis-nord-ouest.
# Avant : créer le dépôt VIDE et public sur https://github.com/new (nom : semis-nord-ouest).
# Lancer : clic droit → « Exécuter avec PowerShell », ou dans PowerShell :
#   powershell -ExecutionPolicy Bypass -File publier.ps1

$ErrorActionPreference = "Stop"
Set-Location -Path $PSScriptRoot
$depot = "https://github.com/vamihermann17-pixel/semis-nord-ouest.git"

# Auteur des commits (demandé une seule fois)
if (-not (git config --global user.name)) {
    $nom = Read-Host "Votre nom (auteur des commits)"
    git config --global user.name "$nom"
}
if (-not (git config --global user.email)) {
    $mail = Read-Host "Votre adresse e-mail GitHub"
    git config --global user.email "$mail"
}

if (-not (Test-Path ".git")) { git init -b main }
git add .
git diff --cached --quiet
if ($LASTEXITCODE -ne 0) {
    git commit -m "Saison des pluies et semis, nord-ouest ivoirien : analyse CHIRPS 1983–2024 et page web"
}
if (-not (git remote)) { git remote add origin $depot }
git push -u origin main

Write-Host ""
Write-Host "Envoi terminé. Étapes suivantes sur GitHub (dépôt semis-nord-ouest) :"
Write-Host " Settings > Pages > Source : Deploy from a branch, branche main, dossier /docs"
Write-Host "Page : https://vamihermann17-pixel.github.io/semis-nord-ouest/"
