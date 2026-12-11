# Le Cercle des Diamants

## Histoire, transmission et engagement humain

**Projet de livre d’Abderrahman EL HISSE — Production : Atelier LN-IA**  
Version de travail 0.1 · Livre et lecteur numérique · 10 décembre 2026

Comment raconter une histoire associative à partir de ses archives, de ses actions et de la parole des personnes qui y contribuent ? **Le Cercle des Diamants** est un projet de livre documentaire consacré à l’association Cercle Des Diamants. Il propose de préserver une mémoire collective, de décrire les pratiques de transmission et de comprendre les choix qui soutiennent l’engagement humain.

Le récit en préparation relie l’histoire du collectif, le partage du savoir, la formation, le mentorat et les relations avec les territoires et les partenaires. Les témoignages effectivement recueillis viendront éclairer les documents. Chaque chapitre doit permettre au lecteur de distinguer les faits établis par les sources, les interprétations proposées et les questions encore ouvertes.

## Une intention éditoriale

Le livre s’adresse aux membres et partenaires du Cercle, aux acteurs associatifs, aux formateurs et aux lecteurs intéressés par la transmission et l’action collective. Il cherche à rendre compréhensibles les initiatives, leur organisation et les expériences humaines qui pourront être documentées.

L’architecture proposée comprend douze chapitres organisés en quatre parties :

1. Comprendre la naissance et le projet.
2. Décrire les formes de transmission.
3. Agir avec les territoires et les partenaires.
4. Documenter, transmettre et préparer la suite.

Le [cadrage et sommaire](00_PILOTAGE/CADRAGE-ET-SOMMAIRE.md) détaille les questions de chaque chapitre et les pièces à réunir.

## État du livre

Le manuscrit est commencé : une [introduction](03_MANUSCRIT/INTRODUCTION.md) et un [chapitre pilote](03_MANUSCRIT/CH01_PILOTE.md) sont disponibles en version de travail. Le dépôt réunit également un dossier éditorial, des registres documentaires, des propositions de couverture et des outils de production. Les autres chapitres restent à développer à partir des archives et des entretiens.

**Le projet ne constitue pas, à ce stade, un livre officiel de l’association.** Aucun partenariat éditorial ou financier n’est établi par ce dossier. Abderrahman EL HISSE assure la responsabilité éditoriale et décide des interprétations, de la version à publier et de son périmètre de diffusion. Les validations restent suivies dans les registres dédiés.

## Lire le livre numérique

Le dossier [`mini-site/`](mini-site/) contient une application **Vite et TypeScript** qui propose une lecture page à page de l’introduction et du chapitre pilote. Sa présentation associe le bleu profond, des accents dorés et une page claire, en continuité avec la couverture du livre. Le texte et sa lisibilité guident la composition.

La couverture ouvre le parcours. Le lecteur peut ensuite parcourir les textes disponibles, consulter leur dossier éditorial et rejoindre une page qui explique la suite du travail. Les chapitres non rédigés restent annoncés comme tels.

### Une navigation mesurée

| Commande | Comportement |
| --- | --- |
| **Précédente / Suivante** | Reculer ou avancer d’une page ; les bornes du livre désactivent la commande correspondante |
| **Balayage tactile horizontal** | Tourner une page avec un geste net ; le défilement vertical reste disponible pour les pages longues |
| **Touches gauche / droite** | Parcourir une page à la fois, hors champs de saisie et sommaire ouvert |
| **Début / Fin** | Rejoindre la couverture ou la dernière page |
| **Sommaire** | Accéder directement aux sections disponibles |
| **Curseur de progression** | Rejoindre une page précise, avec indication de sa position dans le livre |
| **A− / A+** | Ajuster la taille du texte dans les limites prévues |
| **Historique du navigateur** | Retrouver les pages visitées avec les commandes retour et avance |

Les transitions utilisent une translation et une légère rotation de la page. La préférence système de réduction des animations est respectée. La dernière page lue et la taille du texte sont mémorisées uniquement dans le navigateur, lorsque son stockage local est disponible. Les adresses avec fragment permettent de partager une page du lecteur une fois hébergé.

### Lancer la version locale

**Sous Windows : double-cliquer sur [`VISUALISER-LE-LIVRE.cmd`](VISUALISER-LE-LIVRE.cmd), à la racine du projet.** Le lanceur installe les dépendances si elles sont absentes, démarre Vite et ouvre le navigateur lorsque le site est prêt. Garder sa fenêtre ouverte pendant la lecture ; utiliser `Ctrl+C` dans cette fenêtre pour arrêter le serveur. Si le port habituel est occupé, Vite choisit un autre port et ouvre l’adresse correspondante.

Prérequis : Node.js **24 LTS**, avec npm. Depuis la racine du dépôt :

```powershell
cd mini-site
npm.cmd ci
npm.cmd run dev
```

Ouvrir l’adresse locale indiquée par Vite. Sous macOS ou Linux, utiliser `npm` à la place de `npm.cmd`.

Pour contrôler le projet et préparer les fichiers du site :

```powershell
npm.cmd test
npm.cmd run build
npm.cmd run preview
```

La compilation produit `mini-site/dist/`, avec des chemins d’assets relatifs. Le site doit être servi par HTTP ; ouvrir directement `index.html` depuis le disque ne remplace pas le serveur local.

### Publication sur GitHub Pages

Le lecteur est destiné à l’adresse **[Lire Le Cercle des Diamants](https://elhisse-clprepas.github.io/atelier-cercle-des-diamants/)**. Le [dépôt de travail](https://github.com/elhisse-CLPrepas/atelier-cercle-des-diamants) conserve les sources suivies par Git.

Le [workflow Pages](.github/workflows/pages.yml) installe les dépendances verrouillées, exécute les tests et compile le lecteur à chaque push sur `main`. Il publie uniquement `mini-site/dist/`. Les textes de travail inclus dans le lecteur gardent leur statut de proposition ; la publication technique ne vaut pas validation éditoriale.

Le fichier `deploiement.json` à la racine du site indique le commit effectivement déployé. Les sources originales, le dossier privé et les rapports de production ne font pas partie de l’artefact Pages.

### Une seule version des textes

Le lecteur importe directement [`INTRODUCTION.md`](03_MANUSCRIT/INTRODUCTION.md) et [`CH01_PILOTE.md`](03_MANUSCRIT/CH01_PILOTE.md). Les paragraphes, citations et tableaux sont conservés dans leur ordre. La pagination est propre au lecteur et ne correspond pas à celle des PDF sources ou des exports imprimés. Une correction du manuscrit est reprise au prochain lancement ou à la prochaine compilation.

| Fichier | Rôle |
| --- | --- |
| [`mini-site/src/book.ts`](mini-site/src/book.ts) | Découpage du manuscrit et rendu des paragraphes et tableaux |
| [`mini-site/src/main.ts`](mini-site/src/main.ts) | Parcours de lecture, navigation, sommaire et préférences |
| [`mini-site/src/style.css`](mini-site/src/style.css) | Présentation du livre, adaptation aux écrans et animations |
| [`mini-site/tests/book.test.ts`](mini-site/tests/book.test.ts) | Contrôles de conservation des textes, bornes de navigation et échappement HTML |

Les sources originales et le dossier privé ne sont pas embarqués dans le site. Le statut de version de travail reste visible : cette maquette permet la lecture et la préparation éditoriale, sans constituer une édition validée. Le [guide du mini-site](mini-site/README.md) précise son fonctionnement et ses limites.

## Une écriture fondée sur les sources

Les affirmations précises doivent renvoyer à une pièce consultée. La source initiale est la présentation institutionnelle S001, conservée localement dans `01_SOURCES/`. Les références de page correspondent aux pages physiques du PDF, de 1 à 29. Le [registre documentaire](02_RECHERCHE/Registre-sources-web.md) permet de retrouver les références web et leur état de consultation.

Les documents de travail distinguent les statuts `DOCUMENTE`, `CORROBORE`, `A_CONFIRMER`, `PROPOSITION`, `TEMOIGNAGE_A_RECUEILLIR` et `VALIDE_AUTEUR`. Leurs définitions figurent dans [AGENTS.md](AGENTS.md). Une validation d’auteur porte sur le texte retenu ; elle ne vaut pas vérification historique.

Aucune citation, aucun témoignage ni chiffre d’impact ne doit être inventé. Un objectif annoncé ne peut être présenté comme une réalisation. La provenance et les possibilités de réutilisation des images et témoignages doivent être examinées avant publication.

## Parcourir le projet

| Dossier | Contenu |
| --- | --- |
| `00_PILOTAGE/` | Cadrage éditorial, sommaire, décisions, suivi et journal |
| `01_SOURCES/` | Originaux et extractions fidèles, conservés hors Git |
| `02_RECHERCHE/` | Registres, synthèses documentaires et préparation des entretiens |
| `03_MANUSCRIT/` | Textes du livre en cours de rédaction |
| `04_VALIDATION/` | Audits, fiches de vérification et suivi des validations |
| `05_EDITION/` | Couvertures, mise en forme et exports locaux |
| `06_DIFFUSION/` | Textes de présentation préparés |
| `07_PRIVE/` | Contacts, correspondances et accords non publics, conservés hors Git |
| `08_ATELIER_AGENTS/` | Missions et guides de travail de l’atelier |
| `09_VALORISATION/` | Hypothèses économiques et suivi du temps de production |
| `10_OUTILS/` | Scripts et documentation technique |
| `mini-site/` | Lecteur numérique Vite, styles et tests |

Pour commencer, lire le [cadrage éditorial](00_PILOTAGE/CADRAGE-ET-SOMMAIRE.md), puis l’introduction et le chapitre pilote. Le [suivi des chapitres](00_PILOTAGE/SUIVI-CHAPITRES.csv) indique les travaux à poursuivre ; le [journal des sessions](00_PILOTAGE/JOURNAL-SESSION.md) conserve la trace des interventions. L’[accueil local](OUVRIR-LE-PROJET.html) et le [guide de prise en main](LISEZ-MOI.md) complètent cette navigation.

## Poursuivre la rédaction

La prochaine étape proposée est de préparer la fiche autonome de vérification du chapitre 1, puis une version datée à soumettre à la lecture de l’auteur. Les questions non résolues seront conservées dans une fiche séparée. Les chapitres suivants seront enrichis avec des archives identifiées et des témoignages attribués.

L’Atelier LN-IA accompagne la documentation, la préparation des textes et leur mise en forme. Les décisions éditoriales restent celles de l’auteur. Les envois à des tiers et la publication nécessitent une instruction explicite.

## Versionnement et conservation

Ce dépôt assure le suivi local des fichiers retenus pour Git. Les sources originales, le dossier privé, plusieurs exports et les fichiers temporaires sont exclus par le [.gitignore](.gitignore). Ils peuvent donc être absents d’une copie du dépôt et doivent faire l’objet d’une sauvegarde séparée. Le [guide de versionnement local](10_OUTILS/VERSIONNEMENT-LOCAL.md) décrit les commandes utiles.

La présence d’un document ou d’un visuel dans ce dossier ne vaut pas autorisation de reproduction ou de diffusion.

---

**Statut de ce README : PROPOSITION de présentation éditoriale, à relire par l’auteur.** Il s’appuie sur les documents de cadrage et de suivi du projet ; il n’ajoute pas de fait historique sur l’association.
