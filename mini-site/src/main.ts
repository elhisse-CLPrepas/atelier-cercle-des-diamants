import './style.css';
import introduction from '../../03_MANUSCRIT/INTRODUCTION.md?raw';
import chapterOne from '../../03_MANUSCRIT/CH01_PILOTE.md?raw';
import cover from '../../05_EDITION/Couverture-Cercle-Des-Diamants-LN-IA.png';
import { manuscriptPages, clampPage, escapeHtml, renderBlock, type Page } from './book';

const pages: Page[] = [
  { id: 'couverture', chapter: 'Ouverture', title: 'Le Cercle des Diamants', blocks: [], kind: 'cover' },
  ...manuscriptPages(introduction, 'Introduction', 'introduction'),
  ...manuscriptPages(chapterOne, 'Chapitre 1', 'chapitre-1'),
  { id: 'suite', chapter: 'Pour poursuivre', title: 'Une histoire qui reste à écrire', kind: 'end', blocks: [
    'Le manuscrit disponible s’arrête ici. Les autres chapitres du plan restent à développer avec des archives identifiées et des témoignages effectivement recueillis.',
    'La prochaine étape proposée est la préparation de la fiche de vérification du chapitre 1, puis d’une version datée à relire par l’auteur.',
    'Source de travail : S001, présentation institutionnelle fournie en PDF, 2026, 29 pages physiques. Les références restent celles du manuscrit. Les originaux et les documents privés ne sont pas intégrés à ce lecteur.',
    'Couverture : création originale assistée par IA, conservée dans le dossier d’édition. Sa présence dans cette maquette ne vaut pas autorisation de réutilisation par un tiers.'
  ] }
];
const storage = {
  read(key: string) { try { return localStorage.getItem(key); } catch { return null; } },
  write(key: string, value: string) { try { localStorage.setItem(key, value); } catch { /* Reading works without storage. */ } }
};
const hashId = location.hash.slice(1);
let index = Math.max(0, pages.findIndex(page => page.id === (hashId || storage.read('diamants-page'))));
let animation: Animation | undefined;
let fontSize = Number(storage.read('diamants-font')) || 19;
fontSize = Math.min(25, Math.max(17, fontSize));
const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');

document.querySelector<HTMLDivElement>('#app')!.innerHTML = `
  <a class="skip-link" href="#page">Aller au texte</a>
  <header class="masthead"><a class="brand" href="#couverture" aria-label="Revenir à la couverture"><span class="diamond" aria-hidden="true">◇</span><span>LE CERCLE<br><strong>DES DIAMANTS</strong></span></a><div class="edition">LA BIBLIOTHÈQUE DE L’ATELIER<span>Édition de travail · Décembre 2026</span></div><button id="contents-open" class="outline">Sommaire <span aria-hidden="true">☰</span></button></header>
  <main class="reader-layout"><aside class="editorial"><div class="eyebrow">UN LIVRE EN CONSTRUCTION</div><h1>Le Cercle <br>des Diamants.<br><em>Le livre.</em></h1><p>Histoire, transmission<br>et engagement humain.</p><div class="author">Abderrahman EL HISSE<span>Une production Atelier LN-IA</span></div><div class="editorial-note"><span class="small-rule"></span>Une lecture des archives et des pratiques du collectif, ouverte aux voix qui restent à recueillir.</div><button id="begin" class="text-button">Commencer l’introduction</button><span class="working">PROPOSITION ÉDITORIALE · V0.1</span></aside>
  <section class="reading-area" aria-label="Livre numérique"><div class="book-meta"><span id="chapter-label"></span><div class="type-controls" role="group" aria-label="Taille du texte"><button id="font-less" aria-label="Réduire la taille du texte">A−</button><button id="font-more" aria-label="Agrandir la taille du texte">A+</button></div></div><div class="book-shell"><article id="page" tabindex="0" aria-label="Page du livre"></article></div><div class="reader-controls"><button id="previous" class="nav-button">Précédente</button><span id="page-count" aria-live="polite" aria-atomic="true"></span><button id="next" class="nav-button">Suivante</button></div><label class="progress-label" for="progress"><span>Votre parcours de lecture</span><span id="percent"></span></label><input id="progress" type="range" min="1" max="${pages.length}" step="1" aria-label="Rejoindre une page"/><p class="gesture-hint">Balayez les pages · Utilisez les touches gauche et droite</p></section></main>
  <footer class="site-footer"><span>ATELIER LN-IA <span aria-hidden="true">/</span> MÉMOIRE & TRANSMISSION</span><span>Projet indépendant · Manuscrit non validé pour publication</span></footer>
  <dialog id="contents"><div class="dialog-heading"><div><span class="eyebrow">LE PARCOURS DU LIVRE</span><h2>Sommaire</h2></div><button id="contents-close" class="outline">Fermer</button></div><p class="dialog-note">Introduction et chapitre pilote disponibles. Les chapitres suivants sont en préparation.</p><nav id="contents-list" aria-label="Sommaire du livre"></nav><div class="future"><span class="eyebrow">L’ARCHITECTURE PROPOSÉE</span><p>I. Comprendre la naissance et le projet<br>II. Décrire les formes de transmission<br>III. Agir avec les territoires et les partenaires<br>IV. Documenter, transmettre et préparer la suite</p></div></dialog>`;

const element = <T extends HTMLElement>(selector: string) => document.querySelector<T>(selector)!;
const article = element<HTMLElement>('#page');
const progress = element<HTMLInputElement>('#progress');
const dialog = element<HTMLDialogElement>('#contents');
const previous = element<HTMLButtonElement>('#previous');
const next = element<HTMLButtonElement>('#next');

function render(direction = 0) {
  animation?.cancel();
  const page = pages[index];
  article.className = `page ${page.kind || 'text-page'}`;
  article.style.setProperty('--reading-size', `${fontSize}px`);
  article.innerHTML = page.kind === 'cover'
    ? `<div class="cover-art"><img src="${cover}" alt="Couverture du livre Le Cercle des Diamants, Histoire, transmission et engagement humain, par Abderrahman EL HISSE"/><span class="cover-caption">OUVRIR UN LIVRE, PRÉSERVER UNE MÉMOIRE</span></div>`
    : `<div class="page-topline">${escapeHtml(page.chapter)}<span>LE CERCLE DES DIAMANTS</span></div><div class="page-copy"><span class="page-status">VERSION DE TRAVAIL · PROPOSITION</span><h2>${escapeHtml(page.title)}</h2>${page.blocks.map(renderBlock).join('')}</div><div class="folio"><span>Histoire, transmission et engagement humain</span><span>${String(index + 1).padStart(2, '0')}</span></div>`;
  article.scrollTop = 0;
  element('#chapter-label').textContent = page.chapter;
  element('#page-count').textContent = `${index + 1} / ${pages.length}`;
  element('#percent').textContent = `${Math.round(index / (pages.length - 1) * 100)} %`;
  progress.value = String(index + 1);
  progress.setAttribute('aria-valuetext', `Page ${index + 1} sur ${pages.length} : ${page.title}`);
  previous.disabled = index === 0;
  next.disabled = index === pages.length - 1;
  element<HTMLButtonElement>('#font-less').disabled = fontSize <= 17;
  element<HTMLButtonElement>('#font-more').disabled = fontSize >= 25;
  document.querySelectorAll<HTMLButtonElement>('[data-page]').forEach(button => {
    if (Number(button.dataset.page) === index) button.setAttribute('aria-current', 'page');
    else button.removeAttribute('aria-current');
  });
  if (direction && !reducedMotion.matches) animation = article.animate([
    { opacity: .25, transform: `perspective(1400px) translateX(${direction * 35}px) rotateY(${direction * 5}deg)` },
    { opacity: 1, transform: 'perspective(1400px) translateX(0) rotateY(0)' }
  ], { duration: 360, easing: 'cubic-bezier(.22,.68,0,1)' });
}

function go(target: number, updateHistory = true) {
  const bounded = clampPage(target, pages.length);
  if (bounded === index) return;
  const direction = Math.sign(bounded - index);
  index = bounded;
  storage.write('diamants-page', pages[index].id);
  if (updateHistory) history.pushState(null, '', `#${pages[index].id}`);
  render(direction);
}

// One entry for every section, including continuation pages accessible by the slider.
element('#contents-list').innerHTML = pages.map((page, position) => {
  if (position > 0 && pages[position - 1].title === page.title) return '';
  return `<button data-page="${position}"><span><small>${escapeHtml(page.chapter)}</small>${escapeHtml(page.title)}</span><span>${String(position + 1).padStart(2, '0')}</span></button>`;
}).join('');
previous.onclick = () => go(index - 1);
next.onclick = () => go(index + 1);
element('#begin').onclick = () => go(1);
element('#contents-open').onclick = () => dialog.showModal();
element('#contents-close').onclick = () => dialog.close();
dialog.addEventListener('click', event => { if (event.target === dialog) dialog.close(); });
element('#contents-list').addEventListener('click', event => {
  const button = (event.target as HTMLElement).closest<HTMLButtonElement>('[data-page]');
  if (button) { go(Number(button.dataset.page)); dialog.close(); article.focus({ preventScroll: true }); }
});
progress.oninput = () => go(Number(progress.value) - 1);
for (const [selector, delta] of [['#font-less', -1], ['#font-more', 1]] as const) {
  element(selector).onclick = () => { fontSize = Math.min(25, Math.max(17, fontSize + delta)); storage.write('diamants-font', String(fontSize)); render(); };
}
document.addEventListener('keydown', event => {
  if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
  if (dialog.open || (event.target as HTMLElement).closest('input, select, textarea, [contenteditable]')) return;
  if (['ArrowRight', 'ArrowLeft', 'Home', 'End'].includes(event.key)) {
    event.preventDefault();
    go(event.key === 'Home' ? 0 : event.key === 'End' ? pages.length - 1 : index + (event.key === 'ArrowRight' ? 1 : -1));
  }
});
let start: { x: number; y: number; time: number } | null = null;
article.addEventListener('pointerdown', event => { if (event.pointerType !== 'mouse') start = { x: event.clientX, y: event.clientY, time: Date.now() }; });
article.addEventListener('pointerup', event => {
  if (!start) return;
  const dx = event.clientX - start.x;
  const dy = event.clientY - start.y;
  if (Math.abs(dx) > 60 && Math.abs(dx) > Math.abs(dy) * 1.7 && Date.now() - start.time < 1000) go(index + (dx < 0 ? 1 : -1));
  start = null;
});
article.addEventListener('pointercancel', () => { start = null; });
window.addEventListener('hashchange', () => {
  const target = pages.findIndex(page => `#${page.id}` === location.hash);
  if (target >= 0) go(target, false);
});
render();
