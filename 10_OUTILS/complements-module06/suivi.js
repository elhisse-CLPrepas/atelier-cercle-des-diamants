'use strict';
(() => {
  const storageKey = 'lnia-module06-reprise-s22-s23-20261211-v1';
  const cards = [...document.querySelectorAll('[data-task]')];
  const ids = cards.map(card => card.dataset.task);
  const allowedStatuses = ['A_FAIRE', 'EN_COURS', 'TERMINE', 'BLOQUE'];
  const empty = () => Object.fromEntries(ids.map(id => [id, { status: 'A_FAIRE', note: '' }]));
  let state = empty();
  let storageAvailable = true;
  function validate(document) {
    if (!document || document.schema !== 'lnia-reprise-s22-s23' || document.version !== 1 || !document.tasks || typeof document.tasks !== 'object' || Array.isArray(document.tasks)) throw Error('Format de suivi inconnu.');
    if (Object.keys(document.tasks).length !== ids.length || ids.some(id => !Object.hasOwn(document.tasks, id))) throw Error('Les étapes de ce suivi ne correspondent pas à ce parcours.');
    const candidate = empty();
    for (const id of ids) {
      const item = document.tasks[id];
      if (!item || !allowedStatuses.includes(item.status) || typeof item.note !== 'string' || item.note.length > 4000) throw Error('Une observation ou un statut est invalide.');
      candidate[id] = { status: item.status, note: item.note };
    }
    return candidate;
  }
  function serialise() {
    return JSON.stringify({ schema: 'lnia-reprise-s22-s23', version: 1, referenceDate: '2026-12-11', exportedAt: new Date().toISOString(), tasks: state, pedagogicalValidation: 'NON_RECUEILLIE' }, null, 2);
  }
  try {
    const saved = localStorage.getItem(storageKey);
    if (saved) state = validate(JSON.parse(saved));
  } catch {
    storageAvailable = false;
    document.getElementById('import-status').textContent = 'Sauvegarde inaccessible ou illisible : les étapes sont affichées à faire. Reprenez un export JSON si disponible.';
  }
  function summary() {
    const count = Object.values(state).filter(item => item.status === 'TERMINE').length;
    document.getElementById('suivi-summary').textContent = `${count} / ${ids.length} étapes déclarées terminées · Validation pédagogique non recueillie.`;
    document.getElementById('storage-status').textContent = storageAvailable ? 'Suivi enregistré uniquement sur ce navigateur. Exportez le JSON pour le conserver ou le transporter.' : 'Stockage local indisponible : conservez un export JSON avant de fermer la page.';
  }
  function save() {
    try { localStorage.setItem(storageKey, serialise()); storageAvailable = true; }
    catch { storageAvailable = false; }
    summary();
  }
  function paint() {
    for (const card of cards) {
      card.querySelector('[data-status]').value = state[card.dataset.task].status;
      card.querySelector('[data-note]').value = state[card.dataset.task].note;
    }
    summary();
  }
  for (const card of cards) {
    const status = card.querySelector('[data-status]');
    const note = card.querySelector('[data-note]');
    const update = () => { state[card.dataset.task] = { status: status.value, note: note.value }; save(); };
    status.addEventListener('change', update);
    note.addEventListener('input', update);
  }
  function download(name, data, type) {
    const url = URL.createObjectURL(new Blob([data], { type }));
    const anchor = document.createElement('a');
    anchor.href = url;
    anchor.download = name;
    document.body.append(anchor);
    anchor.click();
    anchor.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }
  document.getElementById('export-json').onclick = () => download('suivi-reprise-s22-s23.json', serialise(), 'application/json;charset=utf-8');
  document.getElementById('export-md').onclick = () => {
    const lines = ['# Mon bilan de reprise S22–S23', '', 'Date de référence du parcours : 11 décembre 2026.', `Export réel : ${new Date().toISOString()}.`, '', 'Déclarations personnelles d’avancement ; elles ne valent pas validation pédagogique.', 'Décision du pilote : NON RECUEILLIE.', ''];
    for (const card of cards) {
      const item = state[card.dataset.task];
      lines.push('## ' + card.querySelector('h3').textContent, '', 'Statut déclaré : ' + item.status, '', item.note || 'Observation et référence de preuve : À RENSEIGNER.', '');
    }
    download('bilan-reprise-s22-s23.md', lines.join('\n'), 'text/markdown;charset=utf-8');
  };
  document.getElementById('import-json').addEventListener('change', async event => {
    const file = event.target.files[0];
    if (!file) return;
    try {
      if (file.size > 100000) throw Error('Fichier trop volumineux pour ce suivi.');
      const candidate = validate(JSON.parse((await file.text()).replace(/^\uFEFF/, '')));
      const hasDraft = Object.values(state).some(item => item.status !== 'A_FAIRE' || item.note.trim());
      if (hasDraft && !confirm('Remplacer le suivi actuel ? Exportez-le d’abord pour le conserver.')) return;
      state = candidate;
      paint();
      save();
      document.getElementById('import-status').textContent = 'Suivi repris. Relisez les déclarations et les preuves associées.';
    } catch (error) {
      document.getElementById('import-status').textContent = `Import refusé, suivi actuel conservé : ${error.message}`;
    } finally {
      event.target.value = '';
    }
  });
  paint();
})();
