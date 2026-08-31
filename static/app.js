/* DataProc — client-side table rendering */

const API_URL = '/api/summary';

function $(sel) { return document.querySelector(sel); }

/* ── Tab switching ─────────────────────────────────────────────── */
function switchTab(name) {
  document.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
  document.querySelectorAll('.nav-tab').forEach(b => {
    b.classList.remove('active');
    b.setAttribute('aria-selected', 'false');
  });

  const panel = document.getElementById('tab-' + name);
  const btn   = document.getElementById('btn-' + name);
  if (panel) panel.classList.add('active');
  if (btn) {
    btn.classList.add('active');
    btn.setAttribute('aria-selected', 'true');
  }

  if (name === 'table') loadData();
}

/* ── Data loading ──────────────────────────────────────────────── */
async function loadData() {
  const skeleton = $('#loading-skeleton');
  const error    = $('#error-state');
  const empty    = $('#empty-state');
  const wrap     = $('#data-table-wrap');

  // Reset states
  skeleton.classList.remove('hidden');
  error.classList.add('hidden');
  empty.classList.add('hidden');
  wrap.classList.add('hidden');

  try {
    const res = await fetch(API_URL);
    if (!res.ok) throw new Error('HTTP ' + res.status);

    const data = await res.json();
    skeleton.classList.add('hidden');

    if (!data || data.length === 0) {
      empty.classList.remove('hidden');
      return;
    }

    renderTable(data);
    wrap.classList.remove('hidden');
  } catch (err) {
    skeleton.classList.add('hidden');
    error.classList.remove('hidden');
    console.error('Failed to load summary:', err);
  }
}

function renderTable(rows) {
  const tbody = $('#table-body');
  tbody.innerHTML = '';

  const fmt = new Intl.NumberFormat('en-US', {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  });

  for (const r of rows) {
    const tr = document.createElement('tr');
    tr.innerHTML =
      '<td>' + esc(r.region) + '</td>' +
      '<td>' + esc(r.category) + '</td>' +
      '<td class="num">' + fmt.format(r.sum_value) + '</td>' +
      '<td class="num">' + fmt.format(r.mean_value) + '</td>';
    tbody.appendChild(tr);
  }

  $('#row-count').textContent = rows.length + ' rows';
}

function esc(s) {
  if (s == null) return '';
  const el = document.createElement('span');
  el.textContent = String(s);
  return el.innerHTML;
}

/* ── Refresh button ────────────────────────────────────────────── */
document.addEventListener('DOMContentLoaded', function() {
  const refreshBtn = $('#refresh-btn');
  if (refreshBtn) {
    refreshBtn.addEventListener('click', loadData);
  }
  loadData();
});
