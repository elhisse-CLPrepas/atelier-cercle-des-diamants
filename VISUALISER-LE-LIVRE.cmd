@echo off
setlocal
title Le Cercle des Diamants - Lecteur numerique

echo.
echo   LE CERCLE DES DIAMANTS
echo   Lecteur numerique - Atelier LN-IA
echo.

pushd "%~dp0mini-site" 2>nul
if errorlevel 1 (
  echo ERREUR : le dossier mini-site est introuvable.
  goto :failure
)

where node.exe >nul 2>nul
if errorlevel 1 (
  echo ERREUR : Node.js est introuvable. Installer Node.js 24 LTS,
  echo puis relancer ce fichier depuis une nouvelle fenetre.
  goto :failureInProject
)
where npm.cmd >nul 2>nul
if errorlevel 1 (
  echo ERREUR : npm est introuvable. Verifier l'installation de Node.js.
  goto :failureInProject
)
if not exist "package.json" (
  echo ERREUR : le fichier mini-site\package.json est absent.
  goto :failureInProject
)
if not exist "package-lock.json" (
  echo ERREUR : le fichier mini-site\package-lock.json est absent.
  echo Restaurer ce fichier avant d'installer les dependances.
  goto :failureInProject
)

if /I "%~1"=="--check" goto :check

if not exist "node_modules\.bin\vite.cmd" goto :install
if not exist "node_modules\.bin\tsc.cmd" goto :install
goto :serve

:install
echo Installation des dependances du lecteur. Internet est necessaire.
call npm.cmd ci --no-audit --no-fund
if errorlevel 1 (
  echo ERREUR : l'installation a echoue. Verifier la connexion Internet.
  goto :failureInProject
)

:serve
echo Le navigateur va s'ouvrir lorsque le site sera pret.
echo Garder cette fenetre ouverte pendant la lecture.
echo Pour arreter le serveur : appuyer sur Ctrl+C dans cette fenetre.
echo.
call npm.cmd run dev -- --open --host 127.0.0.1
if errorlevel 1 (
  echo ERREUR : le serveur du lecteur n'a pas pu fonctionner normalement.
  goto :failureInProject
)
popd
exit /b 0

:check
if not exist "node_modules\.bin\vite.cmd" (
  echo Dependances absentes : elles seront installees au lancement normal.
  popd
  exit /b 2
)
if not exist "node_modules\.bin\tsc.cmd" (
  echo Dependances incompletes : elles seront installees au lancement normal.
  popd
  exit /b 2
)
echo Verification reussie : projet, Node.js, npm et dependances presents.
popd
exit /b 0

:failureInProject
popd
:failure
echo.
if /I not "%~1"=="--check" pause
exit /b 1
