const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const workspace = path.resolve(__dirname, '..');
const payload = path.join(workspace, '04_VALIDATION/COMPLEMENTS-MODULE06-2026-12-11/livraison');
const modulePath = 'D:/ATELIERS-Challenge-100-AUTOMNE/ATELIERS-MODULE-06/MODULE06-Challenge-Automne';
const source = fs.readFileSync(path.join(payload, 'assets/js/reste-a-faire-s22-s23.js'), 'utf8');
const ids = ['s22-racine', 's22-demande', 's22-tests', 's22-preuve', 's23-etat', 's23-local', 's23-scenario', 's23-relais'];
const key = 'lnia-module06-reprise-s22-s23-20261211-v1';
const makeElement = () => ({ value: '', textContent: '', events: {}, addEventListener(name, callback) { this.events[name] = callback; } });

function harness({ deniedStorage = false, confirmed = true } = {}) {
  const elements = new Map();
  const get = id => {
    if (!elements.has(id)) elements.set(id, makeElement());
    return elements.get(id);
  };
  const cards = ids.map(id => {
    const status = makeElement();
    const note = makeElement();
    const heading = { textContent: id };
    return { dataset: { task: id }, status, note, querySelector(selector) { return selector === '[data-status]' ? status : selector === '[data-note]' ? note : heading; } };
  });
  const storage = new Map();
  const blobs = [];
  const context = {
    document: { querySelectorAll: () => cards, getElementById: get, body: { append() {} }, createElement: () => ({ click() {}, remove() {} }) },
    localStorage: {
      getItem(name) { if (deniedStorage) throw Error('Storage blocked'); return storage.get(name) || null; },
      setItem(name, value) { if (deniedStorage) throw Error('Storage blocked'); storage.set(name, value); }
    },
    Blob: class { constructor(parts) { this.data = parts.join(''); blobs.push(this); } },
    URL: { createObjectURL: () => 'blob:test', revokeObjectURL() {} },
    setTimeout(callback) { callback(); },
    confirm: () => confirmed,
    console,
  };
  vm.runInNewContext(source, context);
  async function importFile(data) {
    const event = { target: { files: [{ size: data.length, text: async () => data }], value: 'chosen.json' } };
    await get('import-json').events.change(event);
  }
  return { cards, get, storage, blobs, importFile };
}

test('suivi initial vierge : aucun état terminé et aucune validation attribuée', () => {
  const app = harness();
  assert.ok(app.cards.every(card => card.status.value === 'A_FAIRE' && card.note.value === ''));
  assert.match(app.get('suivi-summary').textContent, /^0 \/ 8/);
  assert.match(app.get('suivi-summary').textContent, /non recueillie/);
});

test('export et reprise conservent les observations réelles', async () => {
  const app = harness();
  app.cards[0].status.value = 'EN_COURS';
  app.cards[0].note.value = 'Racine vérifiée, test de lancement encore NON TESTÉ.';
  app.cards[0].note.events.input();
  app.get('export-json').onclick();
  const saved = app.blobs.at(-1).data;
  assert.equal(JSON.parse(saved).tasks['s22-racine'].status, 'EN_COURS');
  const resumed = harness();
  await resumed.importFile(saved);
  assert.equal(resumed.cards[0].note.value, app.cards[0].note.value);
  assert.equal(resumed.cards[0].status.value, 'EN_COURS');
  assert.match(resumed.get('import-status').textContent, /Suivi repris/);
});

test('un import invalide ou une annulation préserve le brouillon', async () => {
  const app = harness({ confirmed: false });
  app.cards[0].note.value = 'Ma preuve existante';
  app.cards[0].note.events.input();
  const before = app.storage.get(key);
  await app.importFile('{"schema":"autre"}');
  assert.equal(app.storage.get(key), before);
  assert.match(app.get('import-status').textContent, /Import refusé/);
  const replacement = JSON.parse(before);
  replacement.tasks['s22-racine'].note = 'Une autre preuve';
  await app.importFile(JSON.stringify(replacement));
  assert.equal(app.storage.get(key), before);
  assert.equal(app.cards[0].note.value, 'Ma preuve existante');
});

test('le suivi reste exportable lorsque le navigateur refuse le stockage', () => {
  const app = harness({ deniedStorage: true });
  app.cards[2].note.value = 'Stockage refusé, observation conservée en mémoire';
  app.cards[2].note.events.input();
  app.get('export-json').onclick();
  assert.equal(JSON.parse(app.blobs.at(-1).data).tasks['s22-tests'].note, app.cards[2].note.value);
  app.get('export-md').onclick();
  assert.match(app.blobs.at(-1).data, /Stockage refusé/);
  assert.match(app.blobs.at(-1).data, /NON RECUEILLIE/);
});

test('extension Studio : messages et S21 conservés, S22 et S23 enrichis sans accès aux brouillons', () => {
  const context = { window: {} };
  vm.createContext(context);
  for (const name of ['messages-data.js', 'replay-s21.js', 'annonce-s23.js']) {
    const file = path.join(modulePath, '03-MESSAGES-WhatsApp', name);
    if (fs.existsSync(file)) vm.runInContext(fs.readFileSync(file, 'utf8'), context);
  }
  const messagesBefore = JSON.stringify(context.window.LNIA_MESSAGES);
  const s21Before = JSON.stringify(context.window.LNIA_MODULE06.sessions.find(session => session.numero === 21));
  const count = context.window.LNIA_MESSAGES.length;
  const extension = fs.readFileSync(path.join(payload, '03-MESSAGES-WhatsApp/complements-s22-s23.js'), 'utf8');
  vm.runInContext(extension, context);
  assert.equal(JSON.stringify(context.window.LNIA_MESSAGES.slice(0, count)), messagesBefore);
  assert.equal(JSON.stringify(context.window.LNIA_MODULE06.sessions.find(session => session.numero === 21)), s21Before);
  assert.equal(context.window.LNIA_MESSAGES.length, count + 2);
  assert.equal(context.window.LNIA_MODULE06.sessions.find(session => session.numero === 22).livrables.length, 5);
  assert.equal(context.window.LNIA_MODULE06.sessions.find(session => session.numero === 23).horaire, '19 h 00 · Heure de Marrakech');
  vm.runInContext(extension, context);
  assert.equal(context.window.LNIA_MESSAGES.length, count + 2);
});
