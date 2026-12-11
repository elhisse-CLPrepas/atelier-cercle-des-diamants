export type Page = { id: string; chapter: string; title: string; blocks: string[]; kind?: 'cover' | 'end' };

// Preserve paragraph order and source citations. Long pages remain vertically scrollable.
export function manuscriptPages(markdown: string, chapter: string, prefix: string): Page[] {
  const blocks = markdown.replace(/^\uFEFF/, '').trim().split(/\r?\n\s*\r?\n/);
  const pages: Page[] = [];
  let title = chapter;
  let current: string[] = [];
  let words = 0;
  const flush = () => {
    if (!current.length) return;
    pages.push({ id: `${prefix}-${pages.length + 1}`, chapter, title, blocks: current });
    current = [];
    words = 0;
  };
  for (const block of blocks) {
    if (/^# /.test(block)) continue;
    if (/^## /.test(block)) { flush(); title = block.slice(3).trim(); continue; }
    const count = block.split(/\s+/).length;
    if (words + count > 220) flush();
    current.push(block);
    words += count;
  }
  flush();
  return pages;
}

export function clampPage(value: number, length: number) {
  return Math.max(0, Math.min(length - 1, Number.isFinite(value) ? Math.trunc(value) : 0));
}

export function escapeHtml(text: string): string {
  return text.replace(/[&<>"']/g, char => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[char]!);
}

export function renderBlock(block: string): string {
  // Only the manuscript's paragraphs and tables are interpreted. Raw HTML is escaped.
  if (block.startsWith('|')) {
    const rows = block.split(/\r?\n/).filter(row => !/^\|[\s:|\-]+\|$/.test(row));
    return `<div class="table-scroll"><table>${rows.map((row, index) => `<tr>${row.split('|').slice(1, -1).map(cell => `<${index ? 'td' : 'th'}>${escapeHtml(cell.trim())}</${index ? 'td' : 'th'}>`).join('')}</tr>`).join('')}</table></div>`;
  }
  return `<p>${escapeHtml(block).replace(/\[S001, ([^\]]+)\]/g, '<span class="citation">[S001, $1]</span>')}</p>`;
}
