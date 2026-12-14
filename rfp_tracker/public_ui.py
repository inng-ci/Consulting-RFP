"""Dependency-free presentation for the public, source-fact-only dashboard."""

PUBLIC_DASHBOARD_CSS = """
:root { --ink:#0E1B33; --muted:#5B6880; --forest:#060F26; --accent:#2F6AB8; --brand:#14306B; --line:#E2E7EE; --background:#F4F6F9; }
* { box-sizing:border-box; }
html { scroll-behavior:smooth; }
body { margin:0; background:var(--background); color:var(--ink); font:15px/1.55 "IBM Plex Sans KR","Pretendard","Noto Sans KR","Malgun Gothic",system-ui,sans-serif; }
a { color:#2F6AB8; } a:hover { text-decoration:underline; }
:focus-visible { outline:3px solid #2F6AB8; outline-offset:3px; }
.skip-link { position:absolute; left:-10000px; top:8px; background:#fff; padding:9px 14px; z-index:20; }
.skip-link:focus { left:12px; }
.sr-only { position:absolute; width:1px; height:1px; padding:0; margin:-1px; overflow:hidden; clip:rect(0,0,0,0); white-space:nowrap; border:0; }
.shell { max-width:1280px; margin:0 auto; padding:24px 22px 60px; }
.hero { background:var(--forest); border-radius:18px; color:#fff; padding:28px 34px; }
.hero .eyebrow { color:#AFC8EE; font-size:12px; letter-spacing:.1em; font-weight:800; }
.hero h1 { max-width:760px; margin:9px 0 8px; font-size:clamp(25px,3vw,36px); line-height:1.23; }
.hero p { max-width:830px; margin:0; color:#EDF2FB; }
.hero-meta { display:flex; flex-wrap:wrap; gap:8px 20px; margin-top:17px; font-size:12px; color:#9AA9C6; }
.kpis { display:grid; grid-template-columns:repeat(5,minmax(0,1fr)); gap:12px; margin:16px 0; }
.kpi { display:flex; flex-direction:column; min-height:118px; padding:16px 20px; background:#fff; border:1px solid var(--line); border-left:5px solid var(--accent); border-radius:12px; color:var(--ink); text-decoration:none; }
.kpi.focus { border-left-color:#14306B; } .kpi.support { border-left-color:#1B8566; } .kpi.reference { border-left-color:#6A778E; } .kpi.urgent { border-left-color:#B9652A; }
.kpi span { font-size:13px; font-weight:700; color:#38475F; }
.kpi strong { font-size:30px; line-height:1.2; margin-top:3px; font-variant-numeric:tabular-nums; }
.kpi small { color:#14306B; margin-top:auto; font-weight:700; }
.grant-callout { display:flex; align-items:center; justify-content:space-between; gap:16px; padding:16px 20px; border:1px solid #C9D1DD; border-left:5px solid #2F6AB8; border-radius:12px; background:#EDF2FB; }
.grant-callout strong { display:block; color:#14306B; font-size:16px; } .grant-callout p { margin:3px 0 0; color:#38475F; font-size:13px; }
.grant-callout button { width:auto; min-height:36px; white-space:nowrap; border-color:#C9D1DD; color:#14306B; font-size:12px; font-weight:800; }
.panel { background:#fff; border:1px solid var(--line); border-radius:16px; padding:24px; margin-top:16px; box-shadow:0 3px 14px rgba(14,27,51,.05); }
.section-head { display:flex; justify-content:space-between; align-items:flex-start; gap:16px; margin-bottom:16px; }
h2 { margin:0; font-size:21px; line-height:1.3; } .section-head p { margin:5px 0 0; color:var(--muted); font-size:13px; }
.section-count { background:#EDF2FB; color:#14306B; font-weight:800; border-radius:999px; padding:5px 11px; white-space:nowrap; }
.lead-list { display:grid; grid-template-columns:repeat(auto-fit,minmax(270px,1fr)); gap:12px; list-style:none; padding:0; margin:0; }
.lead-card { height:100%; border:1px solid #E2E7EE; border-radius:12px; padding:17px; background:#FFFFFF; }
.lead-card .eyebrow { color:#14306B; font-size:11px; font-weight:800; letter-spacing:.08em; }
.lead-card h3 { margin:7px 0; font-size:16px; line-height:1.4; }
.lead-card h3 a { color:#14306B; } .lead-card p { margin:0 0 10px; color:var(--muted); font-size:13px; }
.lead-card dl { display:flex; flex-wrap:wrap; gap:10px 22px; margin:0; font-size:12px; }
.lead-card dt { color:var(--muted); } .lead-card dd { margin:0; font-weight:700; }
.urgent-list { display:grid; grid-template-columns:repeat(auto-fit,minmax(270px,1fr)); gap:12px; list-style:none; padding:0; margin:0; }
.urgent-item { border:1px solid #E2E7EE; border-left:5px solid #b7791f; border-radius:10px; padding:14px; background:#fcfdfd; }
.urgent-item.urgent-red { border-left-color:#c53030; } .urgent-item.urgent-deep-red { border-left-color:#7f1d1d; }
.urgent-item h3 { margin:8px 0 5px; font-size:15px; line-height:1.4; }
.urgent-item p { margin:0; color:var(--muted); font-size:12px; }
.urgent-topline { display:flex; align-items:center; flex-wrap:wrap; gap:7px; }
.urgent-topline .deadline-priority { margin-left:0; }
.urgent-tier { font-size:11px; font-weight:800; }
.urgent-tier.tier_1 { color:#14306B; } .urgent-tier.tier_2 { color:#2F6AB8; }
.detail-link { display:inline-block; margin-top:11px; font-size:12px; font-weight:700; }
.empty-lead { grid-column:1/-1; padding:20px; border:1px dashed #C9D1DD; border-radius:10px; background:#F4F6F9; color:#38475F; }
.filters { display:grid; grid-template-columns:minmax(220px,2fr) repeat(5,minmax(125px,1fr)); gap:10px; align-items:end; }
label { display:block; margin-bottom:5px; color:#38475F; font-size:12px; font-weight:800; }
input,select,button { min-height:42px; width:100%; padding:9px 11px; border:1px solid #C9D1DD; border-radius:8px; background:#fff; color:var(--ink); font:inherit; }
button { cursor:pointer; } .filter-actions { display:flex; align-items:center; gap:12px; margin:12px 0 0; }
.filter-actions button { width:auto; min-height:34px; padding:6px 12px; color:#14306B; border-color:#C9D1DD; font-size:12px; font-weight:700; }
.advanced summary { cursor:pointer; color:#2F6AB8; font-size:13px; font-weight:700; }
.advanced-grid { display:grid; grid-template-columns:repeat(2,minmax(170px,1fr)); gap:10px; max-width:520px; padding:12px 0 3px; }
.result-count { margin:17px 0 10px; font-weight:800; font-size:13px; color:#38475F; }
.table-wrap { border:1px solid var(--line); border-radius:10px; overflow-x:auto; }
table { width:100%; min-width:950px; border-collapse:collapse; table-layout:fixed; }
th { background:#EDF2FB; color:#14306B; text-align:left; font-size:12px; letter-spacing:.02em; padding:11px 13px; }
th:nth-child(1) { width:35%; } th:nth-child(2) { width:16%; } th:nth-child(3) { width:18%; } th:nth-child(4) { width:12%; } th:nth-child(5) { width:19%; }
td { border-top:1px solid var(--line); padding:12px 13px; vertical-align:top; font-size:13px; overflow-wrap:anywhere; }
.notice-row:nth-child(4n+3) td { background:#F9FAFC; } .notice-row:hover td { background:#EDF2FB; }
tr[hidden], [hidden] { display:none !important; }
.notice-title { font-size:14px; font-weight:750; line-height:1.45; } .notice-title a { color:#14306B; text-decoration:none; } .notice-title a:hover { text-decoration:underline; }
.tier-tag { display:inline-block; margin-bottom:7px; padding:2px 8px; border-radius:999px; font-size:11px; font-weight:800; }
.tier-tag.tier_1 { background:#14306B; color:#FFFFFF; } .tier-tag.tier_2 { background:#EDF2FB; color:#14306B; } .tier-tag.tier_3 { background:#F4F6F9; color:#5B6880; }
.type-tag { display:inline-block; margin:0 0 7px 5px; padding:2px 8px; border-radius:999px; font-size:11px; font-weight:800; }
.type-tag.grant_application { background:#EDF2FB; color:#2F6AB8; } .type-tag.procurement_bid { background:#F4F6F9; color:#38475F; }
.meta { color:var(--muted); font-size:12px; margin-top:5px; } .number { text-align:right; font-variant-numeric:tabular-nums; font-weight:700; }
.date { margin-top:6px; font-variant-numeric:tabular-nums; }
.active-status,.deadline-priority { display:inline-block; padding:2px 7px; border-radius:6px; font-size:11px; font-weight:800; white-space:nowrap; }
.active-status.active { background:#E6F2EE; color:#1B8566; } .active-status.inactive { background:#F4F6F9; color:#5B6880; }
.deadline-priority { margin-left:5px; border:1px solid; }
.detail-toggle { display:block; width:100%; min-height:0; padding:0; border:0; border-radius:0; background:transparent; color:#2F6AB8; text-align:left; font-size:12px; font-weight:800; }
.detail-toggle::before { content:'▸ '; } .detail-toggle[aria-expanded="true"]::before { content:'▾ '; }
.detail-row td { padding:0 13px 13px; background:#F4F6F9; }
.detail-row:hover td { background:#F4F6F9; }
.docs { width:100%; margin:0; padding:12px; background:#fff; border:1px solid var(--line); border-radius:8px; font-size:12px; font-weight:400; }
.docs p { margin:6px 0; } .document-card { border-top:1px solid var(--line); margin-top:10px; padding-top:8px; }
.document-header { display:flex; flex-wrap:wrap; gap:5px 9px; } .muted,.amount span { color:var(--muted); }
.more { display:block; width:auto; margin:17px auto 0; border-color:#14306B; color:#14306B; font-weight:800; }
.footnote { margin:20px 0 0; color:var(--muted); font-size:12px; }
@media (max-width:900px) { .filters { grid-template-columns:repeat(2,minmax(0,1fr)); } .kpis { grid-template-columns:repeat(2,minmax(0,1fr)); } }
@media (max-width:760px) {
  .shell { padding:12px 12px 42px; } .hero { padding:24px 20px; border-radius:14px; }
  .kpis { grid-template-columns:repeat(2,minmax(0,1fr)); gap:6px; } .kpi { padding:11px; min-height:104px; }
  .kpi span { font-size:11px; } .kpi strong { font-size:24px; } .kpi small { font-size:10px; }
  .panel { padding:16px; } .filters { grid-template-columns:1fr; }
  .grant-callout { display:block; } .grant-callout button { margin-top:10px; width:100%; }
  .table-wrap { border:0; overflow:visible; } table { min-width:0; } thead { position:absolute; width:1px; height:1px; overflow:hidden; clip:rect(0,0,0,0); white-space:nowrap; }
  tbody,tr,td { display:block; width:100%; } tr { border:1px solid var(--line); border-radius:10px; margin:0 0 10px; overflow:hidden; }
  td { display:grid; grid-template-columns:86px minmax(0,1fr); gap:10px; border:0; border-top:1px solid #E2E7EE; padding:9px 12px; }
  td::before { content:attr(data-label); color:var(--muted); font-size:11px; font-weight:800; }
  td.title { display:block; border-top:0; } td.title::before { display:none; } .number { text-align:left; }
  .detail-row { margin-top:-10px; border-top:0; }
  .detail-row td { display:block; padding:0 12px 12px; background:#F4F6F9; }
  .detail-row td::before { display:none; }
  .docs { width:100%; } .notice-row:nth-child(4n+3) td { background:#fff; }
}
@media (max-width:430px) { .kpis { grid-template-columns:1fr 1fr; } }
.theme { display:inline-flex; margin-left:auto; border:1px solid #9AA9C6; border-radius:6px; overflow:hidden; }
.theme button { width:auto; min-height:30px; padding:0 12px; border:0; border-radius:0; background:transparent; color:#fff; font-size:12px; font-weight:700; white-space:nowrap; }
.theme button[aria-pressed="true"] { background:#fff; color:var(--forest); }
.theme button:focus-visible { outline-offset:-3px; }
html[data-theme="ink"] { color-scheme:light; --ink:#000; --muted:#333; --forest:#A3A3A3; --accent:#595959; --brand:#000; --line:#B0B0B0; --background:#CBCBCB; }
html[data-theme="ink"] :is(a,.lead-card h3 a,.notice-title a,.detail-toggle,.advanced summary,.more,.filter-actions button,.grant-callout strong,.grant-callout button,.kpi small,.lead-card .eyebrow,.section-count,th) { color:#000; }
html[data-theme="ink"] :is(.kpi span,.grant-callout p,label,.result-count,.empty-lead) { color:#222; }
html[data-theme="ink"] :focus-visible { outline-color:#000; }
html[data-theme="ink"] .hero, html[data-theme="ink"] .hero :is(.eyebrow,p,.hero-meta) { color:#000; }
html[data-theme="ink"] .theme { border-color:#555; }
html[data-theme="ink"] .theme button { color:#000; }
html[data-theme="ink"] .theme button[aria-pressed="true"] { background:#DEDEDE; color:#000; }
html[data-theme="ink"] :is(.skip-link,.kpi,.panel,.lead-card,.urgent-item,.docs) { background:#DEDEDE; }
html[data-theme="ink"] .panel { box-shadow:none; }
html[data-theme="ink"] :is(.lead-card,.urgent-item,.docs) { background:#D4D4D4; border-color:#A6A6A6; }
html[data-theme="ink"] :is(input,select,.filter-actions button,.grant-callout button,.more) { background:#E6E6E6; border-color:#808080; }
html[data-theme="ink"] .kpi { border-left-color:#8C8C8C; }
html[data-theme="ink"] .kpi.focus { border-left-color:#000; } html[data-theme="ink"] .kpi.support { border-left-color:#595959; } html[data-theme="ink"] .kpi.urgent { border-left-color:#262626; }
html[data-theme="ink"] .grant-callout { background:#CFCFCF; border-color:#A6A6A6; border-left-color:#595959; }
html[data-theme="ink"] :is(.section-count,th) { background:#BDBDBD; }
html[data-theme="ink"] .empty-lead { background:#D4D4D4; border-color:#808080; }
html[data-theme="ink"] .notice-row td { background:#DEDEDE; } html[data-theme="ink"] .notice-row:nth-child(4n+3) td { background:#D6D6D6; }
html[data-theme="ink"] .notice-row:hover td { background:#C8C8C8; }
html[data-theme="ink"] :is(.detail-row,.detail-row:hover) td { background:#CFCFCF; }
html[data-theme="ink"] .urgent-tier:is(.tier_1,.tier_2) { color:#000; }
html[data-theme="ink"] .tier-tag.tier_1 { background:#1F1F1F; color:#fff; } html[data-theme="ink"] .tier-tag.tier_2 { background:#A6A6A6; color:#000; } html[data-theme="ink"] .tier-tag.tier_3 { background:#C8C8C8; color:#222; }
html[data-theme="ink"] :is(.type-tag,.type-tag.grant_application,.type-tag.procurement_bid) { background:#C4C4C4; color:#000; }
html[data-theme="ink"] .active-status.active { background:#B4B4B4; color:#000; } html[data-theme="ink"] .active-status.inactive { background:#CFCFCF; color:#333; }
html[data-theme="ink"] .document-status { background:#C4C4C4 !important; border-color:#808080 !important; color:#000 !important; }
html[data-theme="ink"] .deadline-priority { background:#D0D0D0 !important; border-color:#6E6E6E !important; color:#000 !important; }
html[data-theme="ink"] .deadline-priority.deadline-red { background:#595959 !important; border-color:#595959 !important; color:#fff !important; }
html[data-theme="ink"] .deadline-priority.deadline-deep-red { background:#000 !important; border-color:#000 !important; color:#fff !important; }
html[data-theme="ink"] .urgent-item { border-left-color:#8C8C8C; } html[data-theme="ink"] .urgent-item.urgent-red { border-left-color:#404040; } html[data-theme="ink"] .urgent-item.urgent-deep-red { border-left-color:#000; }
@media (max-width:760px) { .theme { margin-left:0; } }
"""

PUBLIC_DASHBOARD_JS = """
const rows = Array.from(document.querySelectorAll('.notice-row'));
const controls = ['search','tier','notice-type','active','deadline-priority','source','document','deadline'].map(id => document.getElementById(id));
const resultCount = document.getElementById('result-count');
const empty = document.getElementById('empty');
const more = document.getElementById('more');
let limit = 25;
rows.forEach(row => {
  const toggle = row.querySelector('.detail-toggle');
  const detail = document.getElementById(toggle.getAttribute('aria-controls'));
  toggle.addEventListener('click', () => {
    const expanded = toggle.getAttribute('aria-expanded') !== 'true';
    toggle.setAttribute('aria-expanded', String(expanded));
    detail.hidden = !expanded || row.hidden;
  });
});
function matches(row) {
  const query = document.getElementById('search').value.trim().toLocaleLowerCase();
  const tier = document.getElementById('tier').value;
  const noticeType = document.getElementById('notice-type').value;
  const active = document.getElementById('active').value;
  const priority = document.getElementById('deadline-priority').value;
  const source = document.getElementById('source').value;
  const documentStatus = document.getElementById('document').value;
  const deadline = document.getElementById('deadline').value;
  return (!query || row.dataset.search.includes(query))
    && (!tier || row.dataset.tier === tier)
    && (!noticeType || row.dataset.noticeType === noticeType)
    && (!active || row.dataset.active === active)
    && (!priority || (priority === 'urgent' ? row.dataset.urgent === 'true' : row.dataset.deadlineGroup === priority))
    && (!source || row.dataset.source === source)
    && (!documentStatus || row.dataset.document === documentStatus)
    && (!deadline || (row.dataset.deadline && row.dataset.deadline <= deadline));
}
function applyFilters(resetPage = false) {
  if (resetPage) limit = 25;
  const filtered = rows.filter(matches);
  const visible = new Set(filtered.slice(0,limit));
  rows.forEach(row => {
    row.hidden = !visible.has(row);
    const toggle = row.querySelector('.detail-toggle');
    document.getElementById(toggle.getAttribute('aria-controls')).hidden = row.hidden || toggle.getAttribute('aria-expanded') !== 'true';
  });
  resultCount.textContent = filtered.length + '건 검색 · ' + visible.size + '건 표시';
  empty.hidden = filtered.length !== 0;
  more.hidden = filtered.length <= limit;
}
controls.forEach(control => { control.addEventListener('input', () => applyFilters(true)); });
document.getElementById('reset').addEventListener('click', () => {
  controls.forEach(control => { control.value = ''; });
  document.getElementById('active').value = 'active';
  applyFilters(true);
});
document.getElementById('grant-all').addEventListener('click', () => {
  controls.forEach(control => { control.value = ''; });
  document.getElementById('notice-type').value = 'grant_application';
  applyFilters(true);
  document.getElementById('notice-list').scrollIntoView({block:'start', inline:'nearest'});
});
document.querySelectorAll('.kpi[data-tier-target]').forEach(card => {
  card.addEventListener('click', event => {
    event.preventDefault();
    controls.forEach(control => { control.value = ''; });
    document.getElementById('active').value = 'active';
    document.getElementById('tier').value = card.dataset.tierTarget;
    applyFilters(true);
    document.getElementById('notice-list').scrollIntoView({block:'start', inline:'nearest'});
  });
});
more.addEventListener('click', () => { limit += 25; applyFilters(); });
function revealPriorityCard() {
  const id = decodeURIComponent(location.hash.slice(1));
  if (!id.startsWith('notice-')) return;
  const target = document.getElementById(id);
  if (!target) return;
  controls.forEach(control => { control.value = ''; });
  document.getElementById('active').value = target.dataset.active === 'active' ? 'active' : '';
  const index = rows.filter(matches).indexOf(target);
  limit = Math.max(25,index + 1);
  applyFilters();
  const toggle = target.querySelector('.detail-toggle');
  toggle.setAttribute('aria-expanded', 'true');
  document.getElementById(toggle.getAttribute('aria-controls')).hidden = false;
  target.scrollIntoView({block:'center'});
}
window.addEventListener('hashchange', revealPriorityCard);
applyFilters();
revealPriorityCard();
const themeRoot = document.documentElement;
const themePicks = document.querySelectorAll('[data-theme-pick]');
const colourOptions = Array.from(document.getElementById('deadline-priority').options, option => [option, option.textContent]).slice(2);
function markTheme() {
  const ink = themeRoot.dataset.theme === 'ink';
  themePicks.forEach(pick => pick.setAttribute('aria-pressed', String((pick.dataset.themePick === 'ink') === ink)));
  // the filter names the badge colours, which the grey screen does not have
  colourOptions.forEach(([option, text]) => { option.textContent = ink ? text.split(' · ')[0] : text; });
}
themePicks.forEach(pick => pick.addEventListener('click', () => {
  const ink = pick.dataset.themePick === 'ink';
  if (ink) themeRoot.dataset.theme = 'ink'; else delete themeRoot.dataset.theme;
  try { if (ink) localStorage.setItem('ig-theme', 'ink'); else localStorage.removeItem('ig-theme'); } catch (error) {}
  markTheme();
}));
markTheme();
"""
