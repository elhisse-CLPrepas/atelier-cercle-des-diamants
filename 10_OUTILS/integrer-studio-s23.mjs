import { readFile, writeFile, mkdir, cp, access } from 'node:fs/promises';
import { resolve, dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createHash } from 'node:crypto';
import vm from 'node:vm';

const workspace = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const moduleRoot = 'D:/ATELIERS-Challenge-100-AUTOMNE/ATELIERS-MODULE-06/MODULE06-Challenge-Automne';
const destination = join(moduleRoot, '03-MESSAGES-WhatsApp');
const staging = join(workspace, '04_VALIDATION/INTEGRATION-STUDIO-S23-2026-12-11');
const payload = join(staging, 'livraison');
const readerFolder = 'lecteur-cercle-des-diamants';
const messageFile = 'message-annonce-S23-organisation-git-2026-12-11.md';
const digest = value => createHash('sha256').update(value).digest('hex');
const exists = async path => access(path).then(() => true, () => false);

const message = `📣 *Challenge 100 JOURS — Séance S23*
*Organiser son travail, versionner et collaborer avec GitHub*

Bonjour à toutes et à tous,

Pour cette séance S23, nous allons découvrir comment structurer un projet sur son ordinateur, suivre son évolution avec *Git* et partager son code sur *GitHub*.

Un projet avance plus facilement lorsque ses fichiers sont bien organisés et que chaque modification peut être retrouvée. Le versionnement permet de conserver l’historique du travail, de comprendre ce qui a changé et de revenir à une version précédente lorsque cela devient nécessaire.

*Au programme :*

📁 *L’organisation en local* : construire une arborescence claire, nommer les fichiers et distinguer les sources, les documents de travail et les livrables.

🔄 *Les workflows* : adopter un enchaînement de travail régulier — préparer, modifier, vérifier, enregistrer et partager.

🌿 *Git et le versionnement* : examiner l’état du projet, sélectionner les modifications et créer des commits qui décrivent les étapes réalisées.

☁️ *Le suivi et la publication sur GitHub* : relier un dépôt local à un dépôt distant, envoyer ses commits et consulter l’historique. Nous distinguerons aussi le partage du code de la mise en ligne d’un site.

🤝 *La collaboration entre développeurs web* : découvrir les dépôts, les branches, les issues et les pull requests pour proposer des changements, les discuter et les relire ensemble.

GitHub est une plateforme de développement collaboratif. Ses nombreux dépôts publics permettent d’explorer du code source, d’étudier des exemples et de contribuer à des projets, en respectant leurs licences et leurs règles de contribution.

🎯 *L’objectif de S23 : acquérir une méthode pour organiser ses projets, garder une trace de ses choix et préparer un travail collaboratif.*

Préparez votre ordinateur et un petit projet local pour pratiquer pendant la séance.

*À très bientôt pour S23 !*
*Challenge 100 JOURS*
`;

if (process.argv.includes('--install')) {
  const manifest = JSON.parse(await readFile(join(staging, 'manifest.json'), 'utf8'));
  // Refuse to overwrite edits made after preparation.
  for (const [file, hash] of Object.entries(manifest.originals)) {
    if (digest(await readFile(join(destination, file))) !== hash) throw Error(`Le fichier ${file} a changé depuis la préparation. Repréparer avant installation.`);
  }
  for (const file of manifest.newFiles) {
    if (await exists(join(destination, file))) throw Error(`Le nouveau chemin ${file} existe déjà. Aucun remplacement automatique.`);
  }
  const backup = join(moduleRoot, '07-RAPPORTS', `sauvegarde-studio-s23-${new Date().toISOString().replace(/[:.]/g, '-')}`);
  await mkdir(backup, { recursive: true });
  for (const file of Object.keys(manifest.originals)) await cp(join(destination, file), join(backup, file));
  for (const file of [...Object.keys(manifest.originals), ...manifest.newFiles]) {
    await cp(join(payload, file), join(destination, file), { recursive: true });
  }
  for (const [file, hash] of Object.entries(manifest.outputs)) {
    if (digest(await readFile(join(destination, file))) !== hash) throw Error(`Contrôle de copie échoué : ${file}`);
  }
  const report = `# Intégration S23 — 11 décembre 2026

Instruction du pilote : intégrer l’annonce fournie et le lecteur numérique dans le Studio Messages du Module 06.

Fichiers modifiés : index.html et README.md du Studio. Ajouts : ${manifest.newFiles.join(', ')}.

Sauvegarde des fichiers modifiés : ${backup}.

Le message fourni est conservé avec un gras adapté à WhatsApp (une étoile). L’annonce S23 générée d’origine est conservée ; la nouvelle annonce est ajoutée par une extension distincte. Les brouillons locaux ne sont pas remplacés au chargement de la page. Le bouton de reprise utilise la confirmation existante du Studio. Les séances S21, S22 et S24 sont conservées.

Le lecteur est une compilation locale autonome de l’introduction et du chapitre pilote. Il est accessible dans le Studio et dans un nouvel onglet. Il ne constitue pas un livre validé pour publication. Les sources originales et les données privées ne sont pas copiées. Aucun lien local n’est ajouté au texte WhatsApp ; aucune URL publique du lecteur n’est présumée.

Sources : message explicite du pilote dans la session du 11 décembre 2026, Studio existant, manuscrits et couverture du projet Cercle des Diamants. Le pack validé du 4 décembre garde son statut historique ; cette extension est une proposition à relire.

Tests : compilation Vite autonome, absence de dépendance ESM dans le script portable, présence des ressources, contrôle des empreintes des fichiers installés. Le contrôle visuel et les gestes réels restent NON TESTÉS, l’accès navigateur étant indisponible lors de la session précédente. Aucun envoi WhatsApp, aucune modification du journal des envois, aucun push ni déploiement.

Prochaine action : ouvrir le Studio, charger l’annonce S23 dans l’éditeur, relire l’aperçu et essayer le lecteur. Ajouter uniquement un lien public vérifié si une diffusion du lecteur est ensuite décidée.
`;
  await writeFile(join(moduleRoot, '07-RAPPORTS/rapport-integration-studio-s23-2026-12-11.md'), report);
  console.log(JSON.stringify({ installed: destination, backup, verifiedFiles: Object.keys(manifest.outputs).length }, null, 2));
  process.exit(0);
}

await mkdir(payload, { recursive: true });
const originalIndex = await readFile(join(destination, 'index.html'));
const originalReadme = await readFile(join(destination, 'README.md'));
if (originalIndex.toString().includes('annonce-s23-ui.js')) throw Error('Extension déjà intégrée.');
const data = { seance: 'S23', type: 'annonce', file: messageFile, title: 'S23 · Organisation, Git et GitHub — annonce enrichie', text: message.trim() };
await writeFile(join(payload, messageFile), message);
await writeFile(join(payload, 'annonce-s23.js'), `'use strict';\nwindow.LNIA_ANNONCE_S23 = ${JSON.stringify(data, null, 2)};\nwindow.LNIA_MESSAGES.push(window.LNIA_ANNONCE_S23);\n`);

const section = `<section id="annonce-s23" aria-labelledby="annonce-s23-title">
<p class="eyebrow">S23 · ORGANISATION, VERSIONNEMENT ET COLLABORATION</p>
<h2 id="annonce-s23-title">Votre annonce S23 et le lecteur numérique</h2>
<p>Reprenez le message préparé pour les participants du Challenge 100 Jours. Le lecteur du Cercle des Diamants sert d’exemple concret de projet organisé et versionné.</p>
<label for="annonce-s23-texte">Annonce au format WhatsApp</label>
<textarea id="annonce-s23-texte" rows="16" readonly></textarea>
<div class="actions"><button id="annonce-s23-load" type="button">Charger l’annonce S23 dans l’éditeur</button><a href="${messageFile}" download>Télécharger le message</a><a href="${readerFolder}/index.html" target="_blank" rel="noopener">Ouvrir le lecteur numérique</a></div>
<p class="hint">Le bouton de chargement conserve le contrôle de remplacement du brouillon. Le message ne contient aucun lien local à envoyer aux participants. Horaires et connexion restent à préciser séparément avant diffusion.</p>
<details id="annonce-s23-reader"><summary>Afficher le lecteur dans le Studio</summary><p class="hint">Version de travail du livre, à relire. Le texte défile verticalement si nécessaire ; les boutons permettent de passer d’une page à l’autre. Ce lecteur n’est pas joint au texte copié dans WhatsApp.</p><iframe data-reader-src="${readerFolder}/index.html" title="Le Cercle des Diamants — lecteur numérique de travail" loading="lazy" style="width:100%;height:820px;height:min(820px,85vh);min-height:420px;border:1px solid #ccd6d4;border-radius:12px;background:#eef0ec"></iframe></details>
</section>\n`;

let index = originalIndex.toString('utf8');
if (!index.includes('<section id="catalogue">')) throw Error('Point d’insertion du catalogue absent.');
index = index.replace('<section id="catalogue">', section + '<section id="catalogue">');
index = index.replace('<script src="studio-core.js">', '<script src="annonce-s23.js"></script><script src="studio-core.js">');
index = index.replace('</body>', '<script src="annonce-s23-ui.js"></script></body>');
await writeFile(join(payload, 'index.html'), index);
await writeFile(join(payload, 'annonce-s23-ui.js'), `'use strict';
(() => {
  document.getElementById('annonce-s23-texte').value = window.LNIA_ANNONCE_S23.text;
  document.getElementById('annonce-s23-load').onclick = () => {
    const select = document.getElementById('session-select');
    if (select.value !== 'S23') {
      select.value = 'S23';
      select.dispatchEvent(new Event('change'));
    }
    const catalogue = document.getElementById('catalogue-select');
    catalogue.value = window.LNIA_ANNONCE_S23.file;
    catalogue.dispatchEvent(new Event('change'));
    document.getElementById('template').value = 'annonce';
    document.getElementById('template').dispatchEvent(new Event('change'));
    document.getElementById('catalogue-load').click();
    document.getElementById('compose').scrollIntoView({ block: 'start' });
  };
  const details = document.getElementById('annonce-s23-reader');
  details.addEventListener('toggle', () => {
    const frame = details.querySelector('iframe');
    if (details.open && !frame.hasAttribute('src')) frame.src = frame.dataset.readerSrc;
  });
})();
`);
await writeFile(join(payload, 'README.md'), originalReadme.toString('utf8') + `

## Annonce S23 et lecteur numérique — 11 décembre 2026

Ouvrir index.html, puis la section **Votre annonce S23 et le lecteur numérique**. Le message fourni par le pilote est disponible au format WhatsApp dans ${messageFile}. Le bouton **Charger l’annonce S23 dans l’éditeur** sélectionne S23 et reprend le texte avec la protection habituelle du brouillon existant. La bibliothèque conserve aussi l’annonce générée d’origine.

Le bouton **Ouvrir le lecteur numérique** ouvre la compilation locale du livre dans ${readerFolder}/index.html. Le lecteur peut également être affiché dans le Studio en dépliant la section correspondante. Cette compilation utilise un script classique pour permettre la lecture depuis le disque ; aucun serveur Vite ni Node.js n’est nécessaire sur le poste de lecture. L’original Vite reste dans le projet Atelier-Livre-Cercle-Des-Diamants-LN-IA-v0.1 et doit être recompilé pour actualiser cette copie.

Les extensions annonce-s23.js et annonce-s23-ui.js ne modifient pas les messages générés ni les brouillons mémorisés. Une régénération de l’index doit conserver leur chargement, comme celui des extensions replay S21. Le livre reste une proposition de travail, sans validation éditoriale nouvelle. Aucun lien local n’est inclus dans le message destiné à WhatsApp. Aucun envoi n’est effectué. Les horaires et accès de séance doivent être renseignés séparément.
`);

const { build } = await import('../mini-site/node_modules/vite/dist/node/index.js');
await build({
  configFile: false,
  root: join(workspace, 'mini-site'),
  base: './',
  build: { outDir: join(payload, readerFolder), emptyOutDir: false, target: 'es2022', modulePreload: false },
  experimental: { renderBuiltUrl(filename, { hostType }) {
    if (hostType === 'js') return { runtime: `new URL(${JSON.stringify(filename)}, document.baseURI).href` };
    return { relative: true };
  } }
});
const readerIndexPath = join(payload, readerFolder, 'index.html');
let readerIndex = await readFile(readerIndexPath, 'utf8');
readerIndex = readerIndex.replace('type="module" crossorigin', 'defer').replace('rel="stylesheet" crossorigin', 'rel="stylesheet"');
await writeFile(readerIndexPath, readerIndex);

const readerScript = readerIndex.match(/<script[^>]*src="([^"]+)"/)[1];
const readerJs = await readFile(join(payload, readerFolder, readerScript), 'utf8');
if (/import\.meta|\bimport\s*\(|\bexport\s*[{*]/.test(readerJs)) throw Error('La compilation portable contient encore du code ESM.');
new vm.Script(readerJs);
const catalogueContext = { window: {} };
vm.createContext(catalogueContext);
vm.runInContext(await readFile(join(destination, 'messages-data.js'), 'utf8'), catalogueContext);
const oldMessageCount = catalogueContext.window.LNIA_MESSAGES.length;
vm.runInContext(await readFile(join(payload, 'annonce-s23.js'), 'utf8'), catalogueContext);
if (catalogueContext.window.LNIA_MESSAGES.length !== oldMessageCount + 1) throw Error('Ajout de bibliothèque incorrect.');
if (catalogueContext.window.LNIA_ANNONCE_S23.text !== message.trim()) throw Error('Message désynchronisé.');
new vm.Script(await readFile(join(payload, 'annonce-s23-ui.js'), 'utf8'));

const { readdir } = await import('node:fs/promises');
async function filesUnder(directory, prefix = '') {
  const result = [];
  for (const entry of await readdir(directory, { withFileTypes: true })) {
    const relative = join(prefix, entry.name);
    if (entry.isDirectory()) result.push(...await filesUnder(join(directory, entry.name), relative));
    else result.push(relative);
  }
  return result;
}
const outputs = {};
for (const file of await filesUnder(payload)) outputs[file] = digest(await readFile(join(payload, file)));
await writeFile(join(staging, 'manifest.json'), JSON.stringify({
  originals: { 'index.html': digest(originalIndex), 'README.md': digest(originalReadme) },
  newFiles: [messageFile, 'annonce-s23.js', 'annonce-s23-ui.js', readerFolder],
  outputs
}, null, 2));
console.log(JSON.stringify({ prepared: payload, checkedFiles: Object.keys(outputs).length, existingMessagesPreserved: oldMessageCount }, null, 2));
