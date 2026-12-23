'use strict';

const icons = {
  pulse: '<path d="M3 12h4l3-8 4 16 3-8h4"/>',
  grid: '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
  task: '<rect x="5" y="4" width="15" height="17" rx="2"/><path d="M9 4V2h7v2M9 11l2 2 5-5M9 17h6"/>',
  file: '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8Z"/><path d="M14 2v6h6M8 13h8M8 17h5"/>',
  report: '<path d="M9 17v-5M13 17V9M17 17v-3"/><rect x="4" y="3" width="16" height="18" rx="2"/>',
  users: '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2M22 21v-2a4 4 0 0 0-3-3.87M16 3a4 4 0 0 1 0 8"/><circle cx="9" cy="7" r="4"/>',
  bell: '<path d="M18 8a6 6 0 0 0-12 0c0 7-3 7-3 9h18c0-2-3-2-3-9M10 21h4"/>',
  settings: '<path d="M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8Z"/><path d="m9 3 1-1h4l1 3 3 1 3-1 2 4-2 3 1 3-2 4-3-1-3 2-1 2h-4l-1-3-3-1-3 1-2-4 2-3-1-3 2-4 3 1Z"/>',
  search: '<circle cx="10.5" cy="10.5" r="7"/><path d="m16 16 5 5"/>',
  plus: '<path d="M12 5v14M5 12h14"/>',
  more: '<circle cx="5" cy="12" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="19" cy="12" r="1"/>',
  upload: '<path d="M12 16V3m-5 5 5-5 5 5M4 16v5h16v-5"/>',
  download: '<path d="M12 3v13m-5-5 5 5 5-5M4 17v4h16v-4"/>',
  spark: '<path d="m12 3 2.6 6.4L21 12l-6.4 2.6L12 21l-2.6-6.4L3 12l6.4-2.6ZM20 2v4M18 4h4"/>',
  clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  calendar: '<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M7 3v4m10-4v4M3 10h18m-13 4h2m4 0h2m-8 4h2"/>',
  check: '<path d="m5 12 4 4L19 6"/>',
  close: '<path d="m6 6 12 12M6 18 18 6"/>',
  trash: '<path d="M3 6h18M9 6V3h6v3M5 6l1 15h12l1-15M10 10v7M14 10v7"/>',
  link: '<path d="m10 13 4-4M8 16l-1 1a4 4 0 0 1-6-6l4-4a4 4 0 0 1 6 0M16 8l1-1a4 4 0 0 1 6 6l-4 4a4 4 0 0 1-6 0"/>',
  folder: '<path d="M3 5h7l2 3h9v12H3Z"/>',
  menu: '<path d="M3 6h18M3 12h18M3 18h18"/>',
  logout: '<path d="M9 21H4V3h5M10 12h12m-5-5 5 5-5 5"/>',
  chat: '<path d="M21 11a8 8 0 0 1-8 8H7l-5 3V5a3 3 0 0 1 3-3h8a8 8 0 0 1 8 9Z"/>',
  board: '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M9 3v18M15 3v18"/>',
  print: '<path d="M6 9V2h12v7M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="8"/>',
};

const icon = name => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${icons[name] || icons.file}</svg>`;
const esc = v => String(v ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const brandMarkup = () => '<div class="brand"><img class="brand-logo" src="/assets/teampulse-mark-cutout-v3.png" alt="TeamPulse" width="76" height="76"></div>';
const statusNames = {
  todo: 'Chưa bắt đầu',
  in_progress: 'Đang thực hiện',
  in_review: 'Chờ duyệt',
  changes_requested: 'Cần chỉnh sửa',
  blocked: 'Bị chặn',
  confirmed: 'Đã xác nhận',
  cancelled: 'Đã hủy',
};
const eventNames = {
  start: 'bắt đầu làm',
  submit: 'đã gửi duyệt',
  withdraw: 'đã rút yêu cầu duyệt',
  approve: 'đã xác nhận',
  return: 'yêu cầu chỉnh sửa',
  block: 'báo bị chặn',
  reopen: 'mở lại công việc',
  cancel: 'đã hủy việc',
  feedback: 'đã phản hồi',
  plan: 'đã điều chỉnh thứ tự thực hiện',
};
const editableStatuses = new Set(['todo', 'in_progress', 'changes_requested', 'blocked']);
const avatarColors = ['#dfeee7', '#e2eafa', '#f7e8dd', '#ece4f4', '#ddeef3', '#f4e4e8'];
const aiDescriptions = new Map();
const aiSourceByTitle = new Map();
let aiSequential = false;
const sampleTeam = {
  name: 'Đồ án Tư duy thiết kế',
  description: 'Minh bạch đóng góp trong đồ án nhóm — Công sức tự lên tiếng.',
  tasks: [
    'Tổng hợp biên bản phỏng vấn',
    'Vẽ Empathy Map và Persona',
    'Viết chương 2 – Thấu cảm',
    'Brainstorm 30 ý tưởng trên FigJam',
    'Làm wireframe 5 màn hình',
    'Dựng prototype Figma V2',
    'Chuẩn bị biểu mẫu đánh giá SUS',
    'Làm slide thuyết trình',
  ],
};

const params = new URLSearchParams(location.search);
let teamId = params.get('team');
let inviteCode = params.get('invite');
let state = null;
let view = 'overview';
let tab = 'all';
let displayMode = 'list';
const selectedTaskIds = new Set();
let taskSelectionTeam = null;
let filterStatus = '';
let filterUser = '';
let search = '';
let authMode = 'login';
let modalTaskId = null;
let aiDraft = [];
let aiSourceIds = [];
let aiModels = [];
let busy = false;
let actionDone = Promise.resolve();
const draftRestores = new WeakMap();
let polling = false;
let searchTimer;
let coordination = null;
let coordinating = false;
const draftForms = new Set(['task-form', 'evidence-form', 'reason-form', 'create-team-form',
  'feedback-form', 'group-settings-form', 'ai-form', 'documents-form', 'workflow-form']);
const draftTimers = new Map();
const draftQueues = new Map();

function draftInfo(form) {
  if (!me() || !draftForms.has(form.id) || form.dataset.draftComplete) return null;
  const scope = form.id === 'create-team-form' ? 0 : team()?.id || 0;
  const baseKey = [form.id, form.dataset.id || '', form.dataset.edit || '',
    form.dataset.task || '', form.dataset.act || '', form.dataset.parent || ''].join(':');
  const uploadRevision = ['ai-form', 'documents-form'].includes(form.id) ? team()?.upload_revision || 0 : 0;
  const key = uploadRevision ? `u${uploadRevision}:${baseKey}` : baseKey;
  return { team: scope, key, storage: `teampulse-draft:${me().id}:${scope}:${key}` };
}

function draftFields(form) {
  return [...form.elements].filter(el => el.id && ['INPUT', 'TEXTAREA', 'SELECT'].includes(el.tagName) &&
    !['password', 'file', 'submit', 'button'].includes(el.type)).map(el => ({
      id: el.id, value: el.value, checked: el.checked,
    }));
}

function showDraftStatus(form, text) {
  const status = form.querySelector('.draft-status');
  if (status) status.textContent = text;
}

function rememberDraft(form) {
  const info = draftInfo(form);
  if (!info) return;
  form.dataset.draftDirty = 'true';
  form.dataset.draftRevision = String(Number(form.dataset.draftRevision || 0) + 1);
  const draft = { fields: draftFields(form), updated: Date.now() };
  try { localStorage.setItem(info.storage, JSON.stringify(draft)); } catch {}
  clearTimeout(draftTimers.get(info.storage));
  draftTimers.set(info.storage, setTimeout(() => saveDraft(form), 500));
  showDraftStatus(form, 'Đang lưu bản nháp…');
}

function saveDraft(form) {
  const info = draftInfo(form);
  if (!info) return Promise.resolve();
  clearTimeout(draftTimers.get(info.storage));
  if (form.dataset.draftLoading === 'true') {
    form.dataset.saveAfterRestore = 'true';
    return Promise.resolve();
  }
  const fields = draftFields(form);
  const revision = form.dataset.draftRevision;
  const selected = [...form.elements].filter(el => el.type === 'file' && el.id).map(el => ({
    id: el.id, files: [...el.files],
  }));
  const updated = Date.now();
  const previous = draftQueues.get(info.storage) || Promise.resolve();
  const pending = previous.catch(() => {}).then(async () => {
    const count = selected.reduce((sum, item) => sum + item.files.length, 0);
    const bytes = selected.reduce((sum, item) => sum + item.files.reduce((size, file) => size + file.size, 0), 0);
    if (count > 160 || bytes > 8 * 1024 * 1024) throw new Error('Các tệp trong bản nháp vượt 8 MiB.');
    const files = [];
    for (const item of selected) {
      const encoded = [];
      for (const file of item.files) {
        const data = await encodedFile(file);
        encoded.push({ ...data, type: file.type, path: file.webkitRelativePath || '' });
      }
      files.push({ id: item.id, files: encoded });
    }
    await api('draft', { team: info.team, key: info.key, draft: { fields, files, updated } });
    if (form.dataset.draftRevision === revision) {
      showDraftStatus(form, 'Đã lưu bản nháp · Có thể đóng và mở lại để viết tiếp.');
    }
  }).catch(error => showDraftStatus(form, 'Chưa lưu được lên máy chủ. ' + error.message));
  draftQueues.set(info.storage, pending);
  return pending;
}

async function restoreDraft(form) {
  const info = draftInfo(form);
  if (!info) return;
  form.dataset.draftLoading = 'true';
  const status = document.createElement('p');
  status.className = 'draft-status field full';
  status.setAttribute('role', 'status');
  status.textContent = 'Bản nháp được tự động lưu khi bạn nhập.';
  form.prepend(status);
  let local;
  try { local = JSON.parse(localStorage.getItem(info.storage)); } catch {}
  const applyFields = draft => {
    for (const item of draft?.fields || []) {
      const control = document.getElementById(item.id);
      if (!control || control.form !== form || ['file', 'password'].includes(control.type)) continue;
      if (control.id === 'ai-model' && item.value && ![...control.options].some(option => option.value === item.value)) {
        control.add(new Option(item.value, item.value));
      }
      control.value = item.value;
      if (['checkbox', 'radio'].includes(control.type)) control.checked = item.checked;
    }
    if (form.id === 'workflow-form') renderWorkflowRows(form);
  };
  applyFields(local);
  try {
    const { draft: remote } = await api('draft?' + new URLSearchParams({ team: info.team, key: info.key }));
    if (!form.isConnected) return;
    const draft = local && (!remote || local.updated > remote.updated) ? local : remote;
    if (!form.dataset.draftDirty) applyFields(draft);
    for (const item of remote?.files || []) {
      const control = document.getElementById(item.id);
      if (!control || control.form !== form || control.type !== 'file' || control.files.length) continue;
      const transfer = new DataTransfer();
      for (const data of item.files) {
        const file = new File([Uint8Array.from(atob(data.body), ch => ch.charCodeAt(0))],
          data.name, { type: data.type });
        if (data.path) Object.defineProperty(file, 'webkitRelativePath', { value: data.path });
        transfer.items.add(file);
      }
      control.files = transfer.files;
    }
    if (draft && !form.dataset.draftDirty) showDraftStatus(form, 'Đã khôi phục bản nháp và tệp đã chọn.');
  } catch {
    showDraftStatus(form, local ? 'Đã khôi phục chữ đang nhập trên máy này. Chưa kết nối được bản lưu máy chủ.' :
      'Chưa tải được bản nháp từ máy chủ.');
  } finally {
    form.dataset.draftLoading = 'false';
    updateUploadSelection(form);
    if (form.dataset.saveAfterRestore && !form.dataset.draftComplete) saveDraft(form);
  }
}

async function discardDraft(form) {
  const info = draftInfo(form);
  if (!info) return;
  form.dataset.draftComplete = 'true';
  clearTimeout(draftTimers.get(info.storage));
  try { localStorage.removeItem(info.storage); } catch {}
  await draftQueues.get(info.storage);
  try { await api('draft', { team: info.team, key: info.key, delete: true }); } catch {}
}

function saveOpenDrafts() {
  for (const form of dialog.querySelectorAll('form')) saveDraft(form);
}
let calendarMonth = new Date(new Date().getFullYear(), new Date().getMonth(), 1);
let reviewClockKey = '';
const reviewWarningHours = 48;

const dialog = document.getElementById('dialog');
const toastEl = document.getElementById('toast');

function toast(msg, error = false) {
  toastEl.textContent = msg;
  toastEl.classList.toggle('toast-error', error);
  toastEl.classList.add('show');
  clearTimeout(toast.timer);
  toast.timer = setTimeout(() => toastEl.classList.remove('show'), 4500);
}

async function api(path, data) {
  const options = data === undefined ? {} : {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  };
  const res = await fetch('/api/' + path, options);
  const body = await res.json();
  if (!res.ok) throw Object.assign(new Error(body.error || 'Yêu cầu thất bại.'), { status: res.status });
  return body;
}

function selectTeam(id) {
  selectedTaskIds.clear();
  teamId = id == null ? null : String(id);
  inviteCode = null;
  history.replaceState(null, '', teamId ? '/?team=' + teamId : '/');
}

async function readState() {
  const q = new URLSearchParams();
  if (inviteCode) q.set('invite', inviteCode);
  if (teamId) q.set('team', teamId);
  return api('state?' + q);
}

async function refresh(silent = false) {
  state = await readState();
  if (state.user && state.invitation) {
    const existing = state.teams.find(t => t.id === state.invitation.id);
    if (existing) {
      selectTeam(existing.id);
      state = await readState();
    } else if (state.invitation.has_lead) {
      const joined = await api('join', { invite: inviteCode, role: 'member' });
      selectTeam(joined.team);
      state = await readState();
      if (!silent) toast('Bạn đã tham gia nhóm với vai trò Thành viên.');
    }
  }
  if (state.team && !teamId) {
    teamId = String(state.team.id);
  }
  lastStateJson = JSON.stringify(state);
  render();
  if (modalTaskId && dialog.open && state.team?.tasks.some(t => t.id === modalTaskId)) {
    openTaskDetail(modalTaskId);
  }
  if (team() && coordination?.team !== team().id) {
    const historyTeam = team().id;
    try {
      const history = await api('ai-history?' + new URLSearchParams({ team: historyTeam, kind: 'coordination' }));
      if (team()?.id === historyTeam && history.items.length) {
        const previous = history.items[0].result;
        coordination = { team: historyTeam, taskKey: JSON.stringify({ tasks: previous.task_state,
          documents: previous.source_document_ids || [] }), result: previous };
        render();
      }
    } catch {}
  }
}

const team = () => state?.team || null;
const members = () => team()?.members || [];
const tasks = () => team()?.tasks || [];
const isLead = () => team()?.role === 'lead';
const me = () => state?.user || null;
const memberById = id => members().find(m => m.id === id) || null;
const leadMember = () => members().find(m => m.role === 'lead') || null;
const effectiveReviewerId = t => (t.reviewer && memberById(t.reviewer) ? t.reviewer : leadMember()?.id || null);
const unreadCount = () => (state?.notifications || []).filter(n => !n.read_at).length;

function initials(name) {
  return String(name || '?').trim().split(/\s+/).slice(-2).map(x => x[0]).join('').toUpperCase();
}

function avatarHtml(person) {
  const u = typeof person === 'number' ? memberById(person) : person;
  const name = u?.name || 'Thành viên';
  const color = avatarColors[(u?.id || 0) % avatarColors.length];
  const photo = /^data:image\/(jpeg|png|webp);base64,[A-Za-z0-9+/=]+$/.test(u?.avatar || '') ? u.avatar : '';
  return `<span class="avatar ${photo ? 'has-photo' : ''}" style="background:${color};color:#365c62" title="${esc(name)}">${photo ? `<img src="${photo}" alt="Ảnh đại diện ${esc(name)}">` : esc(initials(name))}</span>`;
}

function fmtDate(val) {
  if (!val) return 'Chưa đặt hạn';
  if (/^\d{4}-\d{2}-\d{2}$/.test(val)) {
    const [y, m, d] = val.split('-');
    return `${d}/${m}/${y}`;
  }
  const dt = new Date(val.includes('T') ? val : val.replace(' ', 'T') + 'Z');
  return Number.isNaN(dt.getTime()) ? val : dt.toLocaleDateString('vi-VN', { day: '2-digit', month: '2-digit' });
}

function fmtDateTime(val) {
  if (!val) return '';
  const dt = new Date(val.includes('T') ? val : val.replace(' ', 'T') + 'Z');
  return Number.isNaN(dt.getTime()) ? val : dt.toLocaleString('vi-VN');
}

function ago(val) {
  if (!val) return '';
  const dt = new Date(val.includes('T') ? val : val.replace(' ', 'T') + 'Z');
  const m = Math.max(1, Math.round((Date.now() - dt.getTime()) / 60000));
  return m < 60 ? `${m} phút trước` : m < 1440 ? `${Math.floor(m / 60)} giờ trước` : fmtDate(val);
}

function isDueSoon(t) {
  if (!t.due || t.status === 'confirmed' || t.status === 'cancelled') return false;
  const diff = new Date(t.due + 'T23:59:59').getTime() - Date.now();
  return diff < 3 * 86400000;
}

function isOverdue(t) {
  if (!t.due || t.status === 'confirmed' || t.status === 'cancelled') return false;
  return t.due < new Date().toLocaleDateString('sv-SE');
}

function isBlockedByDep(t) {
  if (!t.depends_on) return false;
  const dep = tasks().find(x => x.id === t.depends_on);
  return dep && dep.status !== 'confirmed';
}

const statusBadge = s => `<span class="status ${s}">${statusNames[s] || s}</span>`;
const btn = (label, action, ico = '', style = '', extra = '') =>
  `<button type="button" class="button ${style}" data-action="${action}" ${extra}>${ico ? icon(ico) : ''}${label}</button>`;
const emptyBox = (text, ico = 'folder') => `<div class="empty">${icon(ico)}${text}</div>`;

function encodedFile(file, limit = 5 * 1024 * 1024) {
  if (!file || !file.name) return Promise.resolve(null);
  if (!file.size || file.size > limit) throw new Error(`File rỗng hoặc vượt dung lượng tối đa ${Math.round(limit / 1024)} KiB.`);
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => resolve({ name: file.name, body: reader.result.split(',')[1] });
    reader.onerror = () => reject(new Error('Không đọc được file.'));
    reader.readAsDataURL(file);
  });
}

async function avatarFromFile(file) {
  if (!['image/jpeg', 'image/png', 'image/webp'].includes(file.type)) throw new Error('Chọn ảnh JPG, PNG hoặc WEBP.');
  if (file.size > 5 * 1024 * 1024) throw new Error('Ảnh đại diện cần nhỏ hơn 5 MB.');
  const bitmap = await createImageBitmap(file);
  try {
    const canvas = document.createElement('canvas');
    canvas.width = 256;
    canvas.height = 256;
    const ctx = canvas.getContext('2d');
    const side = Math.min(bitmap.width, bitmap.height);
    ctx.fillStyle = '#e5f3f3';
    ctx.fillRect(0, 0, 256, 256);
    ctx.drawImage(bitmap, (bitmap.width - side) / 2, (bitmap.height - side) / 2, side, side, 0, 0, 256, 256);
    return canvas.toDataURL('image/jpeg', 0.82);
  } finally {
    bitmap.close();
  }
}

function renderLogin() {
  document.body.classList.add('signed-out');
  const signup = authMode === 'register';
  const inv = state?.invitation;
  document.getElementById('main').innerHTML = `
    <section class="login-layout">
      <div class="login-story">
        ${brandMarkup()}
        <h1>${inv ? `Lời mời vào<br>${esc(inv.name)}` : 'Công sức tự lên tiếng.<br>Không ai phải “tố” ai.'}</h1>
        <p>${inv ? (inv.has_lead ? 'Đăng nhập hoặc tạo tài khoản để tham gia nhóm với vai trò Thành viên.' : 'Đăng nhập để tham gia và chọn vai trò trong nhóm.') : 'Quản lý công việc 7 trạng thái, người duyệt riêng, bằng chứng có phiên bản và bảng đóng góp xuất PDF.'}</p>
        <div class="login-illustration">${icon('users')}<span>Dữ liệu dùng chung thật qua máy chủ Python + SQLite.</span></div>
      </div>
      <div class="login-card">
        <span class="login-eyebrow">${signup ? 'TẠO TÀI KHOẢN MỚI' : 'CHÀO MỪNG TRỞ LẠI'}</span>
        <h2>${signup ? 'Đăng ký TeamPulse' : 'Đăng nhập TeamPulse'}</h2>
        <p class="muted">${signup ? 'Tạo tài khoản riêng để lập nhóm hoặc tham gia qua link mời.' : 'Đăng nhập bằng tên tài khoản hoặc email đã đăng ký.'}</p>
        <div class="auth-switch">
          <button type="button" class="${signup ? '' : 'active'}" data-action="auth-mode" data-mode="login">Đăng nhập</button>
          <button type="button" class="${signup ? 'active' : ''}" data-action="auth-mode" data-mode="register">Đăng ký</button>
        </div>
        <form id="auth-form" class="fields" data-mode="${authMode}">
          ${signup ? `<div class="field full"><label for="auth-name">Tên hiển thị</label><input id="auth-name" name="Tên hiển thị" required maxlength="60" placeholder="Ví dụ: Duy"></div>` : ''}
          ${signup ? `<div class="field full"><label for="auth-email">Email</label><input id="auth-email" name="Email" type="email" required maxlength="254" placeholder="duy@uit.edu.vn"></div>` : ''}
          <div class="field full">
            <label for="auth-user">${signup ? 'Tên tài khoản (username)' : 'Tên tài khoản hoặc Email'}</label>
            <input id="auth-user" name="Tài khoản" required minlength="3" maxlength="254" autocomplete="username" placeholder="${signup ? 'Ví dụ: duy' : 'Nhập username hoặc email'}">
          </div>
          <div class="field full">
            <label for="auth-pass">Mật khẩu</label>
            <input id="auth-pass" name="Mật khẩu" type="password" required minlength="6" maxlength="128" autocomplete="${signup ? 'new-password' : 'current-password'}" placeholder="Tối thiểu 6 ký tự">
          </div>
          <div class="field full"><button type="submit" class="button primary">${signup ? 'Tạo tài khoản' : 'Đăng nhập'}</button></div>
          <p id="signin-error" class="signin-error field full" role="alert"></p>
        </form>
        <div class="login-demo">
          <strong>Mẹo thử 2 vai trò thật</strong>
          <p>Mở thêm một cửa sổ ẩn danh để đăng nhập tài khoản thứ 2 và dán link mời nhóm. Mọi cập nhật tự đồng bộ giữa hai cửa sổ.</p>
        </div>
      </div>
    </section>`;
}

function renderInviteJoin() {
  document.body.classList.remove('signed-out');
  renderShell();
  document.getElementById('main').innerHTML = `
    <div class="empty-onboarding">
      <h1>Tham gia ${esc(state.invitation.name)}</h1>
      <p class="muted" style="margin:10px 0 20px">Nhóm hiện chưa có trưởng nhóm. Chọn vai trò của bạn để tham gia.</p>
      <form id="join-form" class="fields">
        <div class="field full">
          <label for="join-role">Vai trò</label>
          <select id="join-role" name="role">
            <option value="lead">Trưởng nhóm</option>
            <option value="member">Thành viên</option>
          </select>
        </div>
        <div class="field full"><button type="submit" class="button primary">Tham gia nhóm</button></div>
      </form>
    </div>`;
}

function renderShell() {
  const nav = [
    ['overview', 'Tổng quan', 'grid'],
    ['tasks', 'Công việc', 'task'],
    ['documents', 'Tài liệu đồ án', 'folder'],
    ['calendar', 'Lịch deadline', 'calendar'],
    ['reviews', 'Theo dõi duyệt', 'clock'],
    ['evidence', 'Bằng chứng', 'folder'],
    ['report', 'Bảng đóng góp', 'report'],
    ['members', 'Thành viên', 'users'],
    ['notifications', 'Thông báo', 'bell'],
  ];
  const activeTeam = team();
  const activeTaskCount = tasks().filter(t => t.status !== 'cancelled').length;
  document.getElementById('sidebar').innerHTML = `
    ${brandMarkup()}
    <div class="project-pick">
      <label for="project-select">KHÔNG GIAN NHÓM</label>
      <select id="project-select" aria-label="Chọn nhóm">
        ${state.teams.length ? state.teams.map(g => `<option value="${g.id}" ${activeTeam && g.id === activeTeam.id ? 'selected' : ''}>${esc(g.name)}</option>`).join('') : '<option value="">Chưa có nhóm</option>'}
      </select>
    </div>
    <div class="nav-label">LÀM VIỆC CÙNG NHAU</div>
    <nav>
      ${nav.map(([id, label, ico]) => `
        <button type="button" class="nav-item ${view === id ? 'active' : ''}" data-action="nav" data-view="${id}" ${view === id ? 'aria-current="page"' : ''}>
          ${icon(ico)}${label}
          ${id === 'tasks' && activeTeam ? `<span class="count">${activeTaskCount}</span>` : ''}
          ${id === 'notifications' && unreadCount() ? `<span class="count">${unreadCount()}</span>` : ''}
        </button>`).join('')}
    </nav>
    <div class="nav-bottom">
      <button type="button" class="nav-item" data-action="profile">${icon('users')}Tài khoản của tôi</button>
      <button type="button" class="nav-item ${view === 'settings' ? 'active' : ''}" data-action="nav" data-view="settings">${icon('settings')}Cài đặt nhóm</button>
      <div class="profile">
        ${avatarHtml(me())}
        <div><strong>${esc(me().name)}</strong><small>${esc(me().email || me().username)}</small></div>
        <button type="button" class="icon-button" data-action="profile" aria-label="Mở hồ sơ">${icon('more')}</button>
      </div>
    </div>`;

  document.getElementById('topbar').innerHTML = `
    <button type="button" class="icon-button mobile-menu" data-action="menu" aria-label="Mở menu">${icon('menu')}</button>
    <div class="breadcrumb"><span class="muted">Không gian nhóm</span><span class="sep">/</span><strong>${esc(activeTeam?.name || 'TeamPulse')}</strong></div>
    <div class="top-actions">
      <label class="search">${icon('search')}<input id="search" aria-label="Tìm công việc" placeholder="Tìm công việc…" value="${esc(search)}"><span class="key">/</span></label>
      <button type="button" class="icon-button bell" data-action="nav" data-view="notifications" aria-label="Thông báo">${icon('bell')}${unreadCount() ? '<i class="bell-dot"></i>' : ''}</button>
      <button type="button" class="account-chip" data-action="profile" aria-label="Hồ sơ ${esc(me().name)}">
        ${avatarHtml(me())}
        <span><strong>${esc(me().name)}</strong><small>${activeTeam ? (isLead() ? 'Trưởng nhóm' : 'Thành viên') : 'Chưa vào nhóm'}</small></span>
      </button>
    </div>`;
}

function pageHead(title, subtitle, actions = '') {
  return `<div class="page-head"><div><h1>${title}</h1><p>${subtitle}</p></div><div class="head-actions">${actions}</div></div>`;
}

function teamProgress() {
  const active = tasks().filter(t => t.status !== 'cancelled');
  const done = active.filter(t => t.status === 'confirmed');
  return {
    total: active.length,
    doneCount: done.length,
    pct: active.length ? Math.round((done.length * 100) / active.length) : null,
  };
}

function visibleTasks() {
  const q = search.trim().toLocaleLowerCase('vi');
  return tasks().filter(t => {
    if (tab === 'mine' && t.assignee !== me().id) return false;
    if (tab === 'review' && t.status !== 'in_review') return false;
    if (filterStatus && t.status !== filterStatus) return false;
    if (filterUser === 'unassigned' && t.assignee !== null) return false;
    if (filterUser && filterUser !== 'unassigned' && String(t.assignee) !== filterUser) return false;
    if (q) {
      const ownerName = memberById(t.assignee)?.name || '';
      const hay = `${t.title} ${t.description} ${t.scope} ${ownerName}`.toLocaleLowerCase('vi');
      if (!hay.includes(q)) return false;
    }
    return true;
  });
}

function childTasks(id) {
  return tasks().filter(task => task.parent_id === id);
}

function childrenFinished(id) {
  return childTasks(id).every(task => ['confirmed', 'cancelled'].includes(task.status));
}

function hierarchyMarkup(task) {
  const parent = tasks().find(item => item.id === task.parent_id);
  const children = childTasks(task.id).filter(item => item.status !== 'cancelled');
  return `<span class="pill teal">Bước ${tasks().findIndex(item => item.id === task.id) + 1}</span>
    ${parent ? `<button class="hierarchy-link" type="button" data-action="detail" data-id="${parent.id}">↳ ${esc(parent.title)}</button>` : ''}
    ${children.length ? `<span class="pill teal">${children.filter(item => item.status === 'confirmed').length}/${children.length} việc con đã xác nhận</span>` : ''}`;
}

function reviewAge(task) {
  if (task.status !== 'in_review' || !task.submitted_at) return null;
  const value = task.submitted_at;
  const timestamp = Date.parse(value.includes('T') ? value : value.replace(' ', 'T') + 'Z');
  return Number.isNaN(timestamp) ? null : Math.max(0, (Date.now() - timestamp) / 3_600_000);
}

function waitingLabel(task) {
  const hours = reviewAge(task);
  if (hours === null) return 'Chưa có thời điểm gửi duyệt';
  if (hours < 1) return 'Chờ dưới 1 giờ';
  return `Chờ ${Math.floor(hours)} giờ`;
}

function reviewBadge(task) {
  if (task.status !== 'in_review') return '';
  return `<span class="pill ${reviewAge(task) >= reviewWarningHours ? 'warn' : ''}">${waitingLabel(task)}</span>`;
}

function reviewAlerts() {
  return tasks().filter(task => reviewAge(task) !== null && reviewAge(task) >= reviewWarningHours)
    .sort((left, right) => reviewAge(right) - reviewAge(left));
}

function currentReviewClockKey() {
  return tasks().filter(task => task.status === 'in_review')
    .map(task => `${task.id}:${Math.floor(reviewAge(task) ?? -1)}`).join(',');
}

function reviewAlertMarkup() {
  const alerts = reviewAlerts();
  if (!alerts.length) return '';
  return `<section class="review-alert" aria-label="Cảnh báo chờ duyệt">
    ${icon('clock')}<div><strong>${alerts.length} việc chờ duyệt từ ${reviewWarningHours} giờ</strong>
    <p>${esc(alerts[0].title)} · ${waitingLabel(alerts[0])} · Người duyệt ${esc(memberById(effectiveReviewerId(alerts[0]))?.name || 'Chưa có')}</p></div>
    ${btn('Xem việc chờ duyệt', 'nav', '', 'small', 'data-view="reviews"')}</section>`;
}

function reviewsView() {
  const pending = visibleTasks().filter(task => task.status === 'in_review').sort((left, right) =>
    (reviewAge(right) ?? -1) - (reviewAge(left) ?? -1));
  return pageHead('Theo dõi duyệt', `Cảnh báo từ ${reviewWarningHours} giờ, tính từ lần gửi duyệt gần nhất.`) +
    `<section class="panel review-queue"><div class="panel-header"><h2>${pending.length} việc chờ duyệt</h2></div>
    ${pending.map(task => `<div class="review-queue-row"><div>
      <button type="button" class="task-title" data-action="detail" data-id="${task.id}">${esc(task.title)}</button>
      <p>Người duyệt ${esc(memberById(effectiveReviewerId(task))?.name || 'Chưa có')} · Gửi lúc ${task.submitted_at ? fmtDateTime(task.submitted_at) : 'Chưa ghi nhận'}</p>
      </div>${reviewBadge(task)}</div>`).join('') || '<p class="planning-empty">Chưa có việc chờ duyệt.</p>'}</section>`;
}

function localDateKey(date) {
  return [date.getFullYear(), String(date.getMonth() + 1).padStart(2, '0'), String(date.getDate()).padStart(2, '0')].join('-');
}

function calendarView() {
  const year = calendarMonth.getFullYear();
  const month = calendarMonth.getMonth();
  const start = new Date(year, month, 1 - (calendarMonth.getDay() + 6) % 7);
  const today = localDateKey(new Date());
  const list = visibleTasks();
  const dueDates = new Map();
  for (const task of list) {
    if (task.due) {
      if (!dueDates.has(task.due)) dueDates.set(task.due, []);
      dueDates.get(task.due).push(task);
    }
  }
  const cells = Array.from({ length: 42 }, (_, index) => {
    const date = new Date(start.getFullYear(), start.getMonth(), start.getDate() + index);
    const key = localDateKey(date);
    const items = dueDates.get(key) || [];
    return `<div class="deadline-day ${date.getMonth() !== month ? 'outside-month' : ''} ${key === today ? 'is-today' : ''}" data-date="${key}">
      <time datetime="${key}" aria-label="${fmtDate(key)}">${date.getDate()}</time>
      ${key === team().due ? '<span class="project-deadline">Hạn đồ án</span>' : ''}
      ${items.map(task => `<button type="button" class="calendar-task ${isOverdue(task) ? 'overdue' : ''}" data-action="detail" data-id="${task.id}" title="${esc(task.title)} · ${statusNames[task.status]}">
        <i class="calendar-dot ${task.status}"></i><span>${esc(task.title)}</span>
        <small>${esc(memberById(task.assignee)?.name || 'Chưa giao')}</small></button>`).join('')}</div>`;
  }).join('');
  const undated = list.filter(task => !task.due);
  return pageHead('Lịch deadline', 'Chọn một công việc để xem chi tiết, bằng chứng và gửi duyệt.',
    isLead() ? btn('Tạo công việc', 'new-task', 'plus', 'primary') : '') +
    `<section class="panel deadline-calendar">
      <div class="panel-header"><h2>Tháng ${month + 1} / ${year}</h2><div class="calendar-controls">
        ${btn('←', 'calendar-prev', '', 'small', 'aria-label="Tháng trước"')}
        ${btn('Hôm nay', 'calendar-today', '', 'small')}
        ${btn('→', 'calendar-next', '', 'small', 'aria-label="Tháng sau"')}
      </div></div>
      <div class="calendar-filters"><label>Người phụ trách<select id="filter-user"><option value="">Tất cả thành viên</option><option value="unassigned" ${filterUser === 'unassigned' ? 'selected' : ''}>Chưa giao</option>${members().map(member => `<option value="${member.id}" ${String(member.id) === filterUser ? 'selected' : ''}>${esc(member.name)}</option>`).join('')}</select></label>
      <label>Trạng thái<select id="filter-status"><option value="">Tất cả trạng thái</option>${Object.entries(statusNames).map(([key, label]) => `<option value="${key}" ${key === filterStatus ? 'selected' : ''}>${label}</option>`).join('')}</select></label></div>
      <div class="calendar-scroll"><div class="calendar-weekdays">${['Thứ 2', 'Thứ 3', 'Thứ 4', 'Thứ 5', 'Thứ 6', 'Thứ 7', 'Chủ nhật'].map(day => `<span>${day}</span>`).join('')}</div><div class="calendar-grid">${cells}</div></div>
      <p class="calendar-legend">Màu trạng thái theo bảng công việc · Việc quá hạn có viền đỏ.</p>
    </section>
    <section class="panel undated-tasks"><div class="panel-header"><h2>Chưa đặt hạn (${undated.length})</h2></div>
      ${undated.map(task => `<button class="button small" type="button" data-action="detail" data-id="${task.id}">${esc(task.title)}</button>`).join('') || '<p class="muted">Các việc đang hiển thị đều đã có hạn.</p>'}
    </section>`;
}

function taskTable(list) {
  return `<div class="table-wrap"><table><thead><tr>
    <th>Công việc</th><th>Người phụ trách</th><th>Người duyệt</th><th>Trạng thái</th><th>Hạn chót</th><th><span class="sr-only">Chi tiết</span></th>
  </tr></thead><tbody>${list.map(t => {
    const owner = memberById(t.assignee);
    const rev = memberById(effectiveReviewerId(t));
    const evCount = team().evidence.filter(e => e.task_id === t.id && !e.event_id).length;
    const depBlocked = isBlockedByDep(t);
    return `<tr class="${selectedTaskIds.has(t.id) ? 'task-row-selected' : ''}">
      <td class="title-cell">
        <div class="task-row-title">${taskSelectionCheckbox(t)}<button type="button" class="task-title" data-action="detail" data-id="${t.id}">${esc(t.title)}</button></div>
        <div class="task-meta" ${isLead() ? 'style="padding-left:28px"' : ''}>
          ${hierarchyMarkup(t)}${reviewBadge(t)}
          ${icon('file')}${evCount} bằng chứng
          ${depBlocked ? '<span>·</span><span class="pill warn">Chờ việc trước</span>' : ''}
          ${t.scope ? `<span>· ${esc(t.scope)}</span>` : ''}
        </div>
      </td>
      <td>${owner ? `<span class="assignee">${avatarHtml(owner)}<span class="name">${esc(owner.name)}</span></span>` : '<span class="muted">Chưa giao</span>'}</td>
      <td>${rev ? `<span class="assignee">${avatarHtml(rev)}<span class="name">${esc(rev.name)}</span></span>` : '<span class="muted">—</span>'}</td>
      <td>${statusBadge(t.status)}</td>
      <td><span class="deadline ${isDueSoon(t) ? 'soon' : ''}">${fmtDate(t.due)}${isOverdue(t) ? ' · Quá hạn' : ''}</span></td>
      <td><div class="task-row-actions"><button type="button" class="icon-button" data-action="detail" data-id="${t.id}" aria-label="Chi tiết ${esc(t.title)}">${icon('more')}</button>${isLead() ? `<button type="button" class="icon-button delete-task-icon" data-action="delete-task" data-id="${t.id}" aria-label="Xóa công việc ${esc(t.title)}">${icon('trash')}</button>` : ''}</div></td>
    </tr>`;
  }).join('')}</tbody></table></div>`;
}

function taskBoard(list) {
  const cols = [
    ['todo', 'Chưa bắt đầu', t => ['todo', 'cancelled'].includes(t.status)],
    ['in_progress', 'Đang thực hiện', t => ['in_progress', 'changes_requested', 'blocked'].includes(t.status)],
    ['in_review', 'Chờ duyệt', t => t.status === 'in_review'],
    ['confirmed', 'Đã xác nhận', t => t.status === 'confirmed'],
  ];
  return `<div class="board">${cols.map(([, label, pred]) => {
    const items = list.filter(pred);
    return `<div class="board-column"><h3>${label} (${items.length})</h3>${items.map(t => {
      const owner = memberById(t.assignee);
      return `<div class="board-card ${selectedTaskIds.has(t.id) ? 'task-row-selected' : ''}">
        <div style="display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin-bottom:10px">
          ${taskSelectionCheckbox(t)}
          ${statusBadge(t.status)}
          ${isBlockedByDep(t) ? '<span class="pill warn">Chờ việc trước</span>' : ''}
          ${isLead() ? `<button type="button" class="icon-button delete-task-icon" data-action="delete-task" data-id="${t.id}" aria-label="Xóa công việc ${esc(t.title)}">${icon('trash')}</button>` : ''}
        </div>
        <button type="button" class="task-title" data-action="detail" data-id="${t.id}">${esc(t.title)}</button>
        <div class="task-hierarchy">${hierarchyMarkup(t)}${reviewBadge(t)}</div>
        <footer>
          <span>${owner ? avatarHtml(owner) : '<span class="muted" style="font-size:12px">Chưa giao</span>'}</span>
          <span class="deadline ${isDueSoon(t) ? 'soon' : ''}">${fmtDate(t.due)}</span>
        </footer>
      </div>`;
    }).join('') || '<p class="muted" style="font-size:12px;padding:6px">Trống</p>'}</div>`;
  }).join('')}</div>`;
}

function taskPanel(compact = false) {
  const found = visibleTasks();
  const shown = compact && displayMode === 'list' ? found.slice(0, 8) : found;
  const displayedIds = new Set(shown.map(task => task.id));
  for (const id of selectedTaskIds) if (!displayedIds.has(id)) selectedTaskIds.delete(id);
  return `
    <div class="panel-header">
      <div>
        <h2>${compact ? 'Công việc của nhóm' : 'Danh sách công việc'}</h2>
        <small>Thực hiện theo số bước. Bước có phụ thuộc chỉ bắt đầu sau khi bước trước được xác nhận.</small>
        ${isLead() && tasks().some(task => task.status !== 'cancelled') ? btn('Sắp xếp quy trình', 'workflow-order', '', 'small') : ''}
      </div>
      <div style="display:flex;gap:8px;align-items:center">
        <button type="button" class="icon-button" data-action="display" aria-label="Đổi dạng hiển thị" title="${displayMode === 'list' ? 'Xem bảng Kanban 4 cột' : 'Xem dạng danh sách'}">${icon(displayMode === 'list' ? 'board' : 'task')}</button>
        <button type="button" class="icon-button" data-action="export" aria-label="Xuất JSON" title="Xuất dữ liệu JSON">${icon('download')}</button>
      </div>
    </div>
    <div class="view-tabs">
      <button type="button" class="tab ${tab === 'all' ? 'active' : ''}" data-action="tab" data-tab="all">Tất cả công việc</button>
      <button type="button" class="tab ${tab === 'mine' ? 'active' : ''}" data-action="tab" data-tab="mine">Của tôi</button>
      <button type="button" class="tab ${tab === 'review' ? 'active' : ''}" data-action="tab" data-tab="review">Chờ duyệt</button>
    </div>
    <div class="toolbar">
      <label class="sr-only" for="filter-status">Lọc trạng thái</label>
      <select id="filter-status">
        <option value="">Tất cả trạng thái</option>
        ${Object.entries(statusNames).map(([k, v]) => `<option value="${k}" ${filterStatus === k ? 'selected' : ''}>${v}</option>`).join('')}
      </select>
      <label class="sr-only" for="filter-user">Lọc thành viên</label>
      <select id="filter-user">
        <option value="">Tất cả thành viên</option>
        <option value="unassigned" ${filterUser === 'unassigned' ? 'selected' : ''}>Chưa giao</option>
        ${members().map(m => `<option value="${m.id}" ${filterUser === String(m.id) ? 'selected' : ''}>${esc(m.name)}</option>`).join('')}
      </select>
      <button type="button" class="button small right" data-action="display">${icon(displayMode === 'list' ? 'board' : 'task')}${displayMode === 'list' ? 'Bảng Kanban' : 'Danh sách'}</button>
    </div>
    ${isLead() && tasks().length ? `<div class="task-selection-toolbar" aria-label="Chọn và xóa công việc">
      <label><input type="checkbox" class="task-select" data-task-select-all ${shown.length ? '' : 'disabled'}> Chọn ${shown.length} việc đang hiển thị</label>
      <span data-task-selection-count role="status">Đã chọn ${selectedTaskIds.size} việc</span>
      <button type="button" class="button small" data-action="clear-task-selection" ${selectedTaskIds.size ? '' : 'disabled'}>Bỏ chọn</button>
      <button type="button" class="button small danger" data-action="delete-selected-tasks" ${selectedTaskIds.size ? '' : 'disabled'}>${icon('trash')}Xóa đã chọn</button>
      <button type="button" class="button small danger task-delete-all" data-action="delete-all-tasks">Xóa tất cả (${tasks().length})</button>
    </div>` : ''}
    ${found.length ? (displayMode === 'board' ? taskBoard(found) : taskTable(shown)) : emptyBox('Chưa có công việc phù hợp. Thử đổi bộ lọc hoặc tạo công việc mới.', 'task')}
    <div class="panel-footer">
      <span>Hiển thị ${shown.length} / ${found.length} công việc</span>
      <span>Đồng bộ trực tiếp với SQLite</span>
    </div>`;
}

function taskSelectionCheckbox(task) {
  return isLead() ? `<input type="checkbox" class="task-select" data-task-select value="${task.id}" aria-label="Chọn công việc ${esc(task.title)}" ${selectedTaskIds.has(task.id) ? 'checked' : ''}>` : '';
}

function updateTaskSelectionUI() {
  const inputs = [...document.querySelectorAll('[data-task-select]')];
  inputs.forEach(input => {
    input.checked = selectedTaskIds.has(Number(input.value));
    input.closest('tr, .board-card')?.classList.toggle('task-row-selected', input.checked);
  });
  const checked = inputs.filter(input => input.checked).length;
  const all = document.querySelector('[data-task-select-all]');
  if (all) { all.checked = inputs.length > 0 && checked === inputs.length; all.indeterminate = checked > 0 && checked < inputs.length; }
  const count = document.querySelector('[data-task-selection-count]');
  if (count) count.textContent = `Đã chọn ${selectedTaskIds.size} việc`;
  document.querySelectorAll('[data-action="delete-selected-tasks"], [data-action="clear-task-selection"]').forEach(button => { button.disabled = !selectedTaskIds.size; });
}

function openTaskDeletion(ids, all = false) {
  if (!isLead()) return;
  const chosen = tasks().filter(task => ids.includes(task.id));
  if (!chosen.length) return toast('Chọn công việc cần xóa.', true);
  modalTaskId = null;
  openDialog(all ? `Xóa tất cả ${chosen.length} công việc?` : `Xóa ${chosen.length} công việc?`,
    'Xóa công việc cùng bằng chứng, tệp đính kèm và lịch sử duyệt của các việc đó.',
    `<ul class="task-delete-preview">${chosen.slice(0, 5).map(task => `<li>${esc(task.title)}</li>`).join('')}${chosen.length > 5 ? `<li>Và ${chosen.length - 5} việc khác.</li>` : ''}</ul>
    <p class="notice">Các việc còn lại sẽ được nối tới bước trước hoặc cấp cha còn tồn tại. Tài liệu đề bài và tài khoản được giữ. Báo cáo đã chốt sẽ cần cập nhật. Thao tác xóa không thể hoàn tác trên giao diện.</p>
    <div class="dialog-actions">${btn('Giữ lại', 'close')}<button type="button" class="button danger" data-action="confirm-delete-tasks" data-ids="${esc(JSON.stringify(chosen.map(task => task.id)))}" data-all="${all}">${icon('trash')}Xóa ${chosen.length} công việc</button></div>`);
}

function overviewView() {
  const prog = teamProgress();
  const active = tasks().filter(t => t.status !== 'cancelled');
  const working = active.filter(t => ['in_progress', 'changes_requested', 'blocked'].includes(t.status)).length;
  const pending = active.filter(t => t.status === 'in_review').length;
  const soon = active.filter(isDueSoon).length;
  const metrics = [
    ['Tiến độ đã xác nhận', prog.pct === null ? '—' : prog.pct + '%', `${prog.doneCount}/${prog.total} công việc`, 'pulse'],
    ['Đang thực hiện', String(working), 'Gồm đang làm, cần sửa, bị chặn', 'task'],
    ['Chờ duyệt', String(pending), 'Cần người duyệt kiểm tra', 'clock'],
    ['Sắp đến hạn / Quá hạn', String(soon), 'Trong vòng 3 ngày tới', 'bell'],
  ];
  return pageHead(
    'Cùng nhau, đúng tiến độ.',
    `${esc(team().name)} <span class="muted">· ${members().length} thành viên${team().due ? ' · Hạn ' + fmtDate(team().due) : ''}</span>`,
    btn('Tạo nhóm', 'new-group', 'users') + (isLead() ? btn('Tạo công việc', 'new-task', 'plus', 'primary') : '')
  ) + `
    <section class="metrics" aria-label="Tình hình nhóm">
      ${metrics.map(([label, value, foot, ico], i) => `
        <div class="metric">
          <div class="metric-label">${label}${icon(ico)}</div>
          <div class="metric-number">${value}${i === 0 ? `<small>${prog.doneCount}/${prog.total} việc</small>` : ''}</div>
          ${i === 0 ? `<div class="progress"><span style="width:${prog.pct || 0}%"></span></div>` : `<div class="metric-foot">${foot}</div>`}
        </div>`).join('')}
    </section>
    ${reviewAlertMarkup()}
    <div class="dashboard-grid">
      <div>
        <section class="panel">${taskPanel(true)}</section>
        <section class="group-snapshot">
          <div>
            <h3>Một nhóm, cùng một mục tiêu</h3>
            <p>${esc(team().description || 'Gắn bằng chứng, gửi duyệt và cùng xác nhận bảng đóng góp cuối kỳ.')}</p>
          </div>
          <div class="avatar-stack">${members().map(m => avatarHtml(m)).join('')}</div>
          <button type="button" class="text-button" data-action="nav" data-view="members">Xem nhóm ${icon('users')}</button>
        </section>
      </div>
      <aside class="right-rail">
        ${coordinationPanel()}
        <section class="ai-panel">
          <div class="ai-heading">${icon('spark')}<h2>Trợ lý AI chia việc</h2></div>
          <p>Chọn file đề bài hoặc cả thư mục dự án. Backend tự lọc bí mật, phân loại bằng Decision/Flash rồi sinh việc kèm trích dẫn nguồn.</p>
          <button type="button" class="drop-zone" data-action="ai" style="width:100%">${icon('upload')}<strong>Chọn đề bài hoặc thư mục</strong><small>PDF, Word, TXT, MD, CSV hoặc folder project</small></button>
          ${btn('Gợi ý chia việc', 'ai', 'spark', 'primary')}
          <p class="small-note">${state.services.ai_providers?.blue && state.services.ai_providers?.openrouter ? 'Blue LLM chính · OpenRouter 3-model backup' : state.services.ai_providers?.blue ? 'Blue LLM đã sẵn sàng' : state.services.ai_providers?.openrouter ? 'OpenRouter đã sẵn sàng (chưa dán BLUE_LLM_KEY)' : 'Chưa cấu hình API key trong app/.env'}</p>
        </section>
        <section class="panel">
          <div class="panel-header"><h2>Hoạt động gần đây</h2>${icon('clock')}</div>
          <div class="activity-list" tabindex="0" role="region" aria-label="Hoạt động gần đây, cuộn để xem thêm">
            ${(team().events || []).map(ev => `
              <div class="activity">
                <i class="activity-dot"></i>
                <b>${esc(ev.name)}</b> ${eventNames[ev.action] || ev.action} “${esc(ev.task_title)}”${ev.note ? `<br><span class="muted">${esc(ev.note.slice(0, 80))}</span>` : ''}
                <time>${ago(ev.created_at)}</time>
              </div>`).join('') || '<p class="muted">Chưa có hoạt động duyệt việc.</p>'}
          </div>
          ${(team().events || []).length > 3 ? '<small class="activity-scroll-hint">Cuộn trong khung để xem thêm hoạt động.</small>' : ''}
        </section>
      </aside>
    </div>`;
}

function coordinationPanel() {
  const taskKey = coordinationKey();
  const result = coordination?.team === team().id && coordination.taskKey === taskKey ? coordination.result : null;
  return `<section class="panel coordination-panel" aria-labelledby="coordination-title" aria-busy="${coordinating}">
    <div class="panel-header"><h2 id="coordination-title">Agent điều phối</h2>${icon('spark')}</div>
    <div class="coordination-body">
      <p>Gợi ý việc cần ưu tiên từ deadline, việc phụ thuộc và thời gian chờ duyệt.</p>
      <details class="agent-guide"><summary>Cách dùng Agent điều phối</summary>
        <ol><li>Giao người phụ trách, đặt hạn và chọn người duyệt cho các công việc.</li>
        <li>Bấm Phân tích nhóm để xem tối đa 3 việc cần ưu tiên.</li>
        <li>Bấm tên việc để xem bằng chứng, gửi duyệt hoặc xử lý vướng mắc. Khi dữ liệu thay đổi, bấm phân tích lại.</li></ol>
        <p>Agent đưa gợi ý. Thao tác cập nhật và duyệt việc do thành viên có quyền thực hiện. Kết quả được lưu theo tài khoản và nhóm.</p>
        <p>Khi bấm phân tích, tên và tình trạng tối đa 3 việc cùng trích đoạn tối đa 3 tài liệu đang dùng được gửi tới Blue LLM.</p>
      </details>
      <p>${team()?.documents?.filter(doc => doc.active).length || 0} tài liệu đang dùng cho đồ án. ${btn('Xem tài liệu', 'nav', '', 'small', 'data-view="documents"')}</p>
      <button type="button" class="button primary" data-action="coordinate" ${coordinating || !state.services.ai_providers?.blue ? 'disabled' : ''}>
        ${coordinating ? 'Đang phân tích…' : 'Phân tích nhóm'}
      </button>
      ${!state.services.ai_providers?.blue ? '<p class="notice">Điền BLUE_LLM_KEY trong app/.env và khởi động lại để dùng Agent.</p>' : ''}
      ${result ? `<div class="coordination-result" tabindex="0" role="region" aria-label="Kết quả Agent điều phối, cuộn để xem thêm">
        ${result.mode === 'rules' ? `<div class="notice">Blue LLM chưa trả lời. ${esc(result.provider_error)} Đây là ưu tiên tạm tính theo quy tắc của ứng dụng. Bạn có thể bấm Phân tích nhóm để thử lại.</div>` : ''}
        <p>${esc(result.summary)}</p>
        ${result.priorities.map(item => {
          const task = tasks().find(task => task.id === item.task_id);
          return task ? `<article class="coordination-item">
            <button type="button" class="task-title" data-action="detail" data-id="${task.id}">${esc(task.title)}</button>
            <p>${esc(item.reason)}</p><p class="coordination-step">${esc(item.next_step)}</p>
          </article>` : '';
        }).join('')}
        <small>${result.generated_at ? 'Phân tích lúc ' + esc(fmtDateTime(result.generated_at)) : ''}${result.cached ? ' · Kết quả đã lưu trong 5 phút' : ''}</small>
      </div><small class="coordination-scroll-hint">Cuộn trong khung kết quả để xem thêm.</small>` : ''}
    </div></section>`;
}

function coordinationKey() {
  return JSON.stringify({ tasks: tasks().map(task => ['id', 'title', 'status', 'assignee', 'reviewer',
    'due', 'parent_id', 'depends_on', 'submitted_at'].map(key => task[key] ?? null)),
    documents: (team()?.documents || []).filter(doc => doc.active).slice(0, 3).map(doc => doc.id) });
}

function evidenceView() {
  const list = team().evidence.filter(e => !e.event_id);
  return pageHead(
    'Bằng chứng đóng góp',
    'Lưu dấu vết link Drive/GitHub và tệp đính kèm có phiên bản cho từng phần việc hoặc đóng góp chung.',
    btn('Thêm bằng chứng', 'new-evidence', 'plus', 'primary')
  ) + `
    <div class="notice">File đính kèm lưu trực tiếp trên máy chủ SQLite (tối đa 5 MB). Khi chủ sở hữu tải file thay thế, phiên bản cũ vẫn được giữ để báo cáo đã chốt tham chiếu đúng.</div>
    ${list.length ? `<div class="card-grid">${list.map(e => {
      const author = memberById(e.user_id);
      const t = tasks().find(x => x.id === e.task_id);
      return `<article class="file-card">
        <div class="file-icon">${icon(e.url && !e.attachment_id ? 'link' : 'file')}</div>
        <h3>${esc(e.title)}</h3>
        <p>${esc(author?.name || 'Thành viên')} · ${fmtDate(e.created_at)}${e.size ? ` · ${(e.size / 1024).toFixed(1)} KB` : ''}</p>
        <small class="muted">${esc(t ? t.title : 'Đóng góp chung ngoài danh sách việc')}</small>
        <div class="file-actions" style="flex-wrap:wrap">
          ${e.attachment_id ? `<a class="button small" href="/api/attachment/${e.attachment_id}" download>${icon('download')}Tải ${esc(e.filename)}</a>` : ''}
          ${e.url ? `<a class="button small" target="_blank" rel="noopener noreferrer" href="${esc(e.url)}">${icon('link')}Mở link</a>` : ''}
          ${e.task_id ? btn('Xem việc', 'detail', '', 'small', `data-id="${e.task_id}"`) : ''}
          ${e.user_id === me().id ? btn('Sửa', 'edit-evidence', '', 'small subtle', `data-id="${e.id}"`) : ''}
        </div>
      </article>`;
    }).join('')}</div>` : emptyBox('Chưa có bằng chứng nào. Bấm “Thêm bằng chứng” để bắt đầu.')}`;
}

function handoverMarkup(handovers, evList) {
  if (!handovers?.length) return '';
  return `<section class="handover-box">
    <h3>Bàn giao thành viên (${handovers.length})</h3>
    <p class="muted" style="font-size:13px;margin:6px 0 12px">Checkpoint công việc và bằng chứng tại thời điểm thành viên rời nhóm hoặc được mời ra.</p>
    ${handovers.map(r => {
      const done = r.checkpoint.filter(t => t.status === 'confirmed').length;
      return `<details>
        <summary>${esc(r.name)} · ${r.reason === 'removed' ? 'Được mời ra' : 'Đã rời nhóm'} · ${done}/${r.checkpoint.length} việc đã xác nhận</summary>
        ${r.checkpoint.length ? `<ul class="report-list">${r.checkpoint.map(t => `
          <li><strong>${esc(t.title)}</strong> · ${statusNames[t.status] || t.status}${t.due ? ` · Hạn ${fmtDate(t.due)}` : ''}${t.last_review?.note ? `<br><small class="muted">Ghi chú cuối: ${esc(t.last_review.note)}</small>` : ''}</li>`).join('')}</ul>` : '<p class="muted" style="font-size:13px">Không có việc được giao lúc bàn giao.</p>'}
        ${evList.some(e => e.user_id === r.user_id && e.task_id === null) ? `<p style="font-size:13px"><strong>Đóng góp ngoài việc:</strong> ${evList.filter(e => e.user_id === r.user_id && e.task_id === null).map(e => esc(e.title)).join(', ')}</p>` : ''}
      </details>`;
    }).join('')}
  </section>`;
}

function reportChartsHtml(content) {
  const active = content.tasks.filter(x => x.status !== 'cancelled');
  const total = active.length;
  const cDone = active.filter(x => x.status === 'confirmed').length;
  const cRev = active.filter(x => x.status === 'in_review').length;
  const cProg = active.filter(x => ['in_progress', 'changes_requested', 'blocked'].includes(x.status)).length;
  const cTodo = active.filter(x => x.status === 'todo').length;
  const pct = n => (total ? Math.round((n * 100) / total) : 0);
  const maxTasks = Math.max(1, ...content.members.map(m => active.filter(x => x.assignee === m.id).length));
  return `<div class="report-charts">
    <div class="chart-card">
      <h3>Phân bố trạng thái công việc (${cDone}/${total} đã xác nhận · ${pct(cDone)}%)</h3>
      <div class="stacked-bar" aria-label="Biểu đồ trạng thái công việc">
        ${cDone ? `<span class="seg-confirmed" style="width:${(cDone / total) * 100}%"></span>` : ''}
        ${cRev ? `<span class="seg-review" style="width:${(cRev / total) * 100}%"></span>` : ''}
        ${cProg ? `<span class="seg-progress" style="width:${(cProg / total) * 100}%"></span>` : ''}
        ${cTodo ? `<span class="seg-todo" style="width:${(cTodo / total) * 100}%"></span>` : ''}
      </div>
      <div class="chart-legend">
        <span><i class="seg-confirmed"></i>Đã xác nhận: <strong>${cDone}</strong></span>
        <span><i class="seg-review"></i>Chờ duyệt: <strong>${cRev}</strong></span>
        <span><i class="seg-progress"></i>Đang thực hiện: <strong>${cProg}</strong></span>
        <span><i class="seg-todo"></i>Chưa bắt đầu: <strong>${cTodo}</strong></span>
      </div>
    </div>
    <div class="chart-card">
      <h3>Việc đã xác nhận theo thành viên</h3>
      <div class="bar-rows">
        ${content.members.map(m => {
          const assigned = active.filter(x => x.assignee === m.id).length;
          const done = active.filter(x => x.assignee === m.id && x.status === 'confirmed').length;
          const evs = content.evidence.filter(e => e.user_id === m.id && !e.event_id).length;
          const width = assigned ? Math.round((done * 100) / maxTasks) : 0;
          return `<div>
            <div class="bar-row-head"><strong>${esc(m.name)}</strong><small>${done}/${assigned} việc chốt · ${evs} bằng chứng</small></div>
            <div class="bar-track"><div class="bar-fill" style="width:${width}%"></div></div>
          </div>`;
        }).join('') || '<p class="muted" style="font-size:13px">Chưa có thành viên.</p>'}
      </div>
    </div>
  </div>`;
}

function reportView() {
  const t = team();
  const report = t.report;
  const isDraft = !report || report.stale;
  const content = isDraft ? t : report.content;
  return pageHead(
    'Bảng đóng góp & Xuất PDF',
    'Chốt phiên bản đóng góp, cả nhóm cùng xác nhận (hoặc gửi ý kiến không đồng thuận ẩn danh) trước khi in PDF nộp giảng viên.',
    btn('Thêm đóng góp ngoài việc', 'new-evidence', 'plus') +
    (isDraft && isLead() ? btn('Gửi nhóm xác nhận', 'send-report', 'check', 'primary') : '') +
    (!isDraft ? `<button type="button" class="button ${report.ready ? 'primary' : ''}" data-action="print" ${report.ready ? '' : 'disabled'}>${icon('print')}In / Lưu PDF</button>` : '')
  ) + `
    <section class="panel report-box">
      <div id="print-report" class="${report?.ready ? 'print-ready' : ''}">
        <div style="display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:10px;margin-bottom:16px">
          <h2>Bảng tổng hợp đóng góp · ${esc(t.name)}</h2>
          <span class="pill ${report?.ready ? 'teal' : 'warn'}">
            ${isDraft ? (report ? 'Dữ liệu đã đổi · Cần gửi bản mới' : 'Bản nháp') : `Bản v${report.version} · ${report.confirmed.length}/${content.members.length} người xác nhận`}
          </span>
        </div>
        ${!isDraft ? `<p class="muted" style="font-size:13px;margin-bottom:14px">Chốt lúc ${fmtDateTime(report.created_at)}</p>` : ''}
        ${reportChartsHtml(content)}
        <div class="table-wrap">
          <table>
            <thead><tr>
              <th>Thành viên</th><th>Vai trò</th><th>Việc nhận</th><th>Đã xác nhận</th><th>Bằng chứng</th>
              ${isDraft ? '' : '<th>Xác nhận bản này</th>'}
            </tr></thead>
            <tbody>${content.members.map(m => {
              const assigned = content.tasks.filter(x => x.assignee === m.id && x.status !== 'cancelled');
              const done = assigned.filter(x => x.status === 'confirmed');
              const evs = content.evidence.filter(e => e.user_id === m.id && !e.event_id);
              return `<tr>
                <td><strong>${esc(m.name)}</strong></td>
                <td>${m.role === 'lead' ? 'Trưởng nhóm' : 'Thành viên'}</td>
                <td>${assigned.length}</td>
                <td>${done.length}</td>
                <td>${evs.length}</td>
                ${isDraft ? '' : `<td>${report.confirmed.includes(m.id) ? '<span class="pill teal">Đã xác nhận</span>' : '<span class="pill warn">Chưa xác nhận</span>'}</td>`}
              </tr>`;
            }).join('')}</tbody>
          </table>
        </div>
        <h3>Chi tiết công việc & bằng chứng theo thành viên</h3>
        ${content.members.map(m => {
          const assigned = content.tasks.filter(x => x.assignee === m.id);
          const evs = content.evidence.filter(e => e.user_id === m.id && !e.event_id);
          if (!assigned.length && !evs.length) return '';
          return `<h4>${esc(m.name)}</h4>
            ${assigned.length ? `<ul class="report-list">${assigned.map(x => `<li>${esc(x.title)} · <strong>${statusNames[x.status] || x.status}</strong></li>`).join('')}</ul>` : ''}
            ${evs.length ? `<ul class="report-list">${evs.map(e => `<li>Bằng chứng: ${e.url ? `<a href="${esc(e.url)}" target="_blank" rel="noopener noreferrer">${esc(e.title)}</a>` : esc(e.title)}${e.attachment_id ? ` · <a href="/api/attachment/${e.attachment_id}" download>${esc(e.filename)}</a>` : ''}</li>`).join('')}</ul>` : ''}`;
        }).join('') || '<p class="muted">Chưa có công việc hoặc bằng chứng nào.</p>'}
        ${handoverMarkup(content.handovers, content.evidence)}
      </div>

      <div class="report-actions no-print">
        ${!isDraft ? `
          <div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap">
            <span>Phản hồi của bạn: <strong>${report.own_vote === 'confirm' ? 'Đã xác nhận' : report.own_vote === 'object' ? 'Đã gửi ý kiến không đồng thuận' : 'Chưa phản hồi'}</strong></span>
            ${report.own_vote !== 'confirm' ? btn('Xác nhận bản này', 'confirm-report', 'check', 'primary') : ''}
          </div>
          <details class="details-toggle">
            <summary>Gửi ý kiến không đồng thuận (ẩn danh với nhóm)</summary>
            <form id="object-report-form" class="fields" style="margin-top:12px;max-width:540px">
              <div class="field full">
                <label for="obj-note">Lý do không đồng thuận</label>
                <textarea id="obj-note" name="Lý do" required maxlength="500" placeholder="Nêu rõ điểm chưa chính xác trong bảng đóng góp…"></textarea>
              </div>
              <div class="field full"><button type="submit" class="button danger">Gửi ý kiến ẩn danh</button></div>
            </form>
          </details>
          ${report.objections.length ? `<div><h3>Ý kiến không đồng thuận (ẩn danh)</h3><ul class="report-list">${report.objections.map(n => `<li>${esc(n)}</li>`).join('')}</ul></div>` : ''}
          ${!report.ready ? '<p class="muted" style="font-size:13px">Nút <strong>In / Lưu PDF</strong> chỉ mở khi 100% thành viên xác nhận cùng một phiên bản và không còn ý kiến không đồng thuận.</p>' : ''}
        ` : `<p class="muted" style="font-size:13px">${isLead() ? 'Bấm “Gửi nhóm xác nhận” ở góc trên để chốt phiên bản báo cáo cho cả nhóm kiểm tra.' : 'Chờ trưởng nhóm gửi phiên bản bảng đóng góp để cả nhóm xác nhận.'}</p>`}
      </div>
    </section>`;
}

function membersView() {
  const inviteUrl = team().invite ? new URL('/?invite=' + team().invite, location.origin).href : '';
  return pageHead(
    'Thành viên nhóm',
    `${members().length} thành viên cùng thực hiện ${esc(team().name)}.`,
    isLead() ? btn('Xóa nhóm', 'delete-team', 'close', 'danger') : btn('Rời nhóm', 'leave-team', 'logout', 'danger')
  ) + `
    ${inviteUrl ? `<section class="panel" style="padding:20px 23px;margin-bottom:22px">
      <h3>Mời thành viên bằng link</h3>
      <p class="muted" style="font-size:13px;margin-top:6px">Gửi link này cho bạn cùng nhóm (mở ở trình duyệt khác hoặc cửa sổ ẩn danh). Họ sẽ tự động vào nhóm với vai trò Thành viên.</p>
      <div class="invite-box">
        <input id="invite-url" readonly value="${esc(inviteUrl)}" aria-label="Link mời vào nhóm">
        ${btn('Sao chép link', 'copy-invite', 'link', 'primary')}
      </div>
    </section>` : ''}
    <div class="card-grid">
      ${members().map(m => {
        const assigned = tasks().filter(t => t.assignee === m.id && t.status !== 'cancelled');
        const done = assigned.filter(t => t.status === 'confirmed');
        return `<article class="member-card">
          <div class="member-top">
            ${avatarHtml(m)}
            <div>
              <h3>${esc(m.name)} ${m.id === me().id ? '<small class="muted">(bạn)</small>' : ''}</h3>
              <div class="role">${m.role === 'lead' ? 'Trưởng nhóm' : 'Thành viên'}</div>
            </div>
          </div>
          <p><span class="member-email-label">Tài khoản · Email</span>${esc(m.username)}${m.email ? ' · ' + esc(m.email) : ''}</p>
          <div class="member-stats">${assigned.length} việc được giao · ${done.length} đã xác nhận</div>
          ${isLead() && m.id !== me().id ? `<div class="file-actions">
            ${btn('Chuyển trưởng nhóm', 'transfer-lead', '', 'small', `data-id="${m.id}"`)}
            ${btn('Mời ra', 'remove-member', '', 'small danger', `data-id="${m.id}"`)}
          </div>` : ''}
        </article>`;
      }).join('')}
    </div>
    ${handoverMarkup(team().handovers, team().evidence)}`;
}

function notificationsView() {
  const notes = state.notifications || [];
  return pageHead(
    'Thông báo',
    'Thông báo giao việc, nhắc việc, mở lượt phụ thuộc, gửi duyệt và kết quả duyệt.',
    notes.some(n => !n.read_at) ? btn('Đánh dấu tất cả đã đọc', 'read-all', 'check') : ''
  ) + `<div class="panel">
    ${notes.length ? notes.map(n => `
      <article class="notification ${n.read_at ? '' : 'unread'}">
        <span class="notifications-icon">${icon('bell')}</span>
        <div style="flex:1">
          <h3>${esc(n.team_name)}</h3>
          <p>${esc(n.message)}</p>
        </div>
        <div style="display:flex;flex-direction:column;align-items:flex-end;gap:8px">
          <span class="time">${ago(n.created_at)}</span>
          ${n.read_at ? '<small class="muted">Đã đọc</small>' : btn('Đã đọc', 'read-one', '', 'small subtle', `data-id="${n.id}"`)}
        </div>
      </article>`).join('') : emptyBox('Bạn chưa có thông báo nào.', 'bell')}
  </div>`;
}

function settingsView() {
  const t = team();
  return pageHead('Cài đặt nhóm', 'Cập nhật thông tin nhóm, hạn dự án và xuất dữ liệu.') + `
    <div class="settings-grid">
      <section class="panel settings-panel">
        <h2>Thông tin không gian nhóm</h2>
        <form id="group-settings-form" class="fields">
          <div class="field full"><label for="gs-name">Tên nhóm</label><input id="gs-name" name="Tên nhóm" value="${esc(t.name)}" required maxlength="80" ${isLead() ? '' : 'disabled'}></div>
          <div class="field full"><label for="gs-desc">Mục tiêu / Mô tả nhóm</label><textarea id="gs-desc" name="Mô tả nhóm" maxlength="400" ${isLead() ? '' : 'disabled'}>${esc(t.description || '')}</textarea></div>
          <div class="field full"><label for="gs-due">Hạn dự án</label><input id="gs-due" name="Hạn dự án" type="date" value="${esc(t.due || '')}" ${isLead() ? '' : 'disabled'}></div>
          ${isLead() ? '<div class="field full"><button class="button primary" type="submit">Lưu thông tin nhóm</button></div>' : '<p class="muted field full">Chỉ trưởng nhóm mới có thể sửa thông tin này.</p>'}
        </form>
      </section>
      <section class="panel settings-panel">
        <h2>Kết nối & Dữ liệu</h2>
        <div class="setting-row"><span>Cơ sở dữ liệu</span><span class="pill teal">SQLite (Server thật)</span></div>
        <div class="setting-row"><span>Blue LLM (Chính)</span><span class="pill ${state.services.ai_providers?.blue ? 'teal' : 'warn'}">${state.services.ai_providers?.blue ? 'Đã cấu hình' : 'Chưa dán BLUE_LLM_KEY'}</span></div>
        <div class="setting-row"><span>OpenRouter (Backup 3 model)</span><span class="pill ${state.services.ai_providers?.openrouter ? 'teal' : 'warn'}">${state.services.ai_providers?.openrouter ? 'Đã cấu hình' : 'Chưa có API key'}</span></div>
        <div class="setting-row"><span>SMTP Email</span><span class="pill ${state.services.mail ? 'teal' : ''}">${state.services.mail ? 'Đã cấu hình' : 'Dùng thông báo in-app'}</span></div>
        <div class="setting-row"><span>Xuất JSON toàn bộ nhóm</span>${btn('Xuất JSON', 'export', 'download', 'small')}</div>
        <div class="setting-row"><span>Tạo nhóm mới</span>${btn('Tạo nhóm', 'new-group', 'users', 'small subtle')}</div>
        ${isLead() ? `<div class="setting-row"><span><strong>Xóa nhóm này</strong><br><small class="muted">Xóa vĩnh viễn toàn bộ công việc, bằng chứng và báo cáo</small></span>${btn('Xóa nhóm', 'delete-team', 'close', 'small danger')}</div>` : ''}
      </section>
    </div>`;
}

function onboardingView() {
  return `<div class="empty-onboarding">
    <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:14px">
      <h1>Bắt đầu không gian nhóm</h1>
      <div style="display:flex;gap:8px;flex-wrap:wrap">
        ${btn('AI chia việc (File / Folder)', 'ai', 'spark', 'small primary')}
        ${btn('Điền mẫu', 'fill-sample', 'task', 'small subtle')}
      </div>
    </div>
    <p class="muted" style="margin-bottom:16px">Bạn chưa tham gia nhóm nào. Tạo nhóm mới (bạn sẽ tự động là Trưởng nhóm), dùng <strong>AI đọc file/cả folder project</strong> để tự gợi ý danh sách việc, hoặc mở link mời từ trưởng nhóm.</p>
    <button type="button" class="drop-zone" data-action="ai" style="width:100%;margin:0 0 20px">
      ${icon('upload')}<strong>Import file đề bài hoặc cả folder project cho AI chia việc</strong>
      <small>File lẻ → Gemini 4 Hydrogen · Cả folder → Gemini 4 Neon · Backup cuối: OpenRouter</small>
    </button>
    <form id="create-team-form" class="fields">
      <div class="field full"><label for="ct-name">Tên nhóm</label><input id="ct-name" name="Tên nhóm" required maxlength="80" placeholder="Ví dụ: ${sampleTeam.name}"></div>
      <div class="field full"><label for="ct-desc">Mục tiêu nhóm</label><input id="ct-desc" name="Mô tả nhóm" maxlength="400" placeholder="Ví dụ: ${sampleTeam.description}"></div>
      <div class="field full"><label for="ct-due">Hạn dự án</label><input id="ct-due" name="Hạn dự án" type="date"></div>
      <div class="field full"><label for="ct-tasks">Danh sách việc ban đầu (mỗi dòng 1 việc)</label><textarea id="ct-tasks" name="tasks" rows="6" placeholder="${sampleTeam.tasks.join('&#10;')}"></textarea></div>
      <div class="field full"><button type="submit" class="button primary">Tạo nhóm & Bắt đầu</button></div>
    </form>
  </div>`;
}

function render() {
  if (!state) return;
  reviewClockKey = currentReviewClockKey();
  if (!state.user) {
    renderLogin();
    return;
  }
  if (state.invitation && !state.invitation.has_lead && !state.teams.some(t => t.id === state.invitation.id)) {
    renderInviteJoin();
    return;
  }
  document.body.classList.remove('signed-out');
  if (taskSelectionTeam !== team()?.id || !isLead()) {
    selectedTaskIds.clear();
    taskSelectionTeam = team()?.id || null;
  } else {
    const existingIds = new Set(tasks().map(task => task.id));
    for (const id of selectedTaskIds) if (!existingIds.has(id)) selectedTaskIds.delete(id);
  }
  renderShell();
  const main = document.getElementById('main');
  if (!team()) {
    main.innerHTML = onboardingView();
    return;
  }
  const views = {
    overview: overviewView,
    calendar: calendarView,
    documents: documentsView,
    reviews: reviewsView,
    tasks: () => pageHead(
      'Công việc, rõ người rõ hạn.',
      '7 trạng thái chuẩn đặc tả, người duyệt riêng và phụ thuộc công việc.',
      btn('Gợi ý bằng AI', 'ai', 'spark') + (isLead() ? btn('Tạo công việc', 'new-task', 'plus', 'primary') : '')
    ) + `<section class="panel">${taskPanel(false)}</section>`,
    evidence: evidenceView,
    report: reportView,
    members: membersView,
    notifications: notificationsView,
    settings: settingsView,
  };
  main.innerHTML = (views[view] || overviewView)();
  updateTaskSelectionUI();
  for (const form of main.querySelectorAll('form')) draftRestores.set(form, restoreDraft(form));
}

function openConfirmDialog(title, message, confirmAction, extra = '', danger = true) {
  openDialog(
    title,
    'Vui lòng xác nhận trước khi tiếp tục.',
    `<p style="margin:6px 0 18px;font-size:14px;line-height:1.6">${esc(message)}</p>
    <div class="dialog-actions">
      ${btn('Để sau', 'close')}
      <button type="button" class="button ${danger ? 'danger' : 'primary'}" data-action="${confirmAction}" ${extra}>Xác nhận</button>
    </div>`
  );
}

function openDialog(title, subtitle, body) {
  saveOpenDrafts();
  document.getElementById('dialog-body').innerHTML = `
    <div class="dialog-head">
      <div><h2 id="dialog-title">${esc(title)}</h2>${subtitle ? `<p>${esc(subtitle)}</p>` : ''}</div>
      <button type="button" class="icon-button" data-action="close" aria-label="Đóng">${icon('close')}</button>
    </div>${body}`;
  if (!dialog.open) dialog.showModal();
  for (const form of dialog.querySelectorAll('form')) draftRestores.set(form, restoreDraft(form));
}

function memberOptions(selected, allowEmpty = false) {
  return (allowEmpty ? '<option value="">Chưa giao</option>' : '') +
    members().map(m => `<option value="${m.id}" ${String(selected ?? '') === String(m.id) ? 'selected' : ''}>${esc(m.name)}${m.role === 'lead' ? ' (Trưởng nhóm)' : ''}</option>`).join('');
}

function openTaskForm(id = null, parentId = null) {
  if (!isLead()) return toast('Chỉ trưởng nhóm mới có quyền tạo hoặc sửa phân công.', true);
  const t = id ? tasks().find(x => x.id === id) : null;
  if (t && !editableStatuses.has(t.status)) return toast('Rút yêu cầu duyệt hoặc mở lại việc trước khi sửa chi tiết.', true);
  const defaultRev = t ? effectiveReviewerId(t) : leadMember()?.id;
  openDialog(
    t ? 'Điều chỉnh công việc' : 'Tạo công việc mới',
    'Chốt người phụ trách, người duyệt riêng, hạn chót và phụ thuộc việc trước.',
    `<form id="task-form" data-id="${t?.id || ''}" data-parent="${parentId || ''}">
      <div class="fields">
        <div class="field full"><label for="tf-title">Tên công việc</label><input id="tf-title" name="Tên việc" required maxlength="120" value="${esc(t?.title || '')}" placeholder="Ví dụ: Tổng hợp biên bản phỏng vấn"></div>
        <div class="field full"><label for="tf-desc">Mô tả & tiêu chí hoàn thành</label><textarea id="tf-desc" name="Mô tả" maxlength="800" placeholder="Kết quả cần bàn giao là gì?">${esc(t?.description || '')}</textarea></div>
        <div class="field"><label for="tf-assignee">Người phụ trách</label><select id="tf-assignee" name="assignee">${memberOptions(t?.assignee ?? '', true)}</select></div>
        <div class="field"><label for="tf-reviewer">Người duyệt (Reviewer)</label><select id="tf-reviewer" name="reviewer">${memberOptions(defaultRev, false)}</select></div>
        <div class="field"><label for="tf-due">Hạn chót</label><input id="tf-due" name="Hạn chót" type="date" value="${esc(t?.due || '')}"></div>
        <div class="field"><label for="tf-scope">Phạm vi phụ trách</label><input id="tf-scope" name="Phạm vi" maxlength="200" value="${esc(t?.scope || '')}" placeholder="Ví dụ: Chương 2 · Thấu cảm"></div>
        <div class="field full"><label for="tf-dep">Chờ việc trước (phụ thuộc)</label><select id="tf-dep" name="depends_on"><option value="">Làm độc lập</option>${tasks().filter(x => x.id !== t?.id && x.status !== 'cancelled').map(x => `<option value="${x.id}" ${t?.depends_on === x.id ? 'selected' : ''}>${esc(x.title)}</option>`).join('')}</select></div>
        <div class="field full"><label for="tf-parent">Công việc cha</label><select id="tf-parent" name="parent_id"><option value="">Công việc độc lập</option>${tasks().filter(x => x.id !== t?.id && editableStatuses.has(x.status)).map(x => `<option value="${x.id}" ${(t?.parent_id ?? parentId) === x.id ? 'selected' : ''}>${esc(x.title)}</option>`).join('')}</select><small>Việc cha được gửi duyệt khi các việc con đã được xác nhận hoặc hủy.</small></div>
        <div class="field full"><label for="tf-source">Link tài liệu Drive / Repo GitHub</label><input id="tf-source" name="Link tài liệu" type="url" maxlength="1000" value="${esc(t?.source || '')}" placeholder="https://docs.google.com/… hoặc https://github.com/…"></div>
        <div class="field full"><label for="tf-document">Tài liệu nguồn trong đồ án</label><select id="tf-document" name="source_document_id"><option value="">Chưa gắn tài liệu</option>${(team()?.documents || []).map(doc => `<option value="${doc.id}" ${doc.id === t?.source_document_id ? 'selected' : ''}>${esc(doc.path)} · #${doc.id}</option>`).join('')}</select></div>
      </div>
      <div class="dialog-actions">${btn('Để sau', 'close')}<button type="submit" class="button primary">${t ? 'Lưu thay đổi' : 'Tạo công việc'}</button></div>
    </form>`
  );
}

function evidenceRowsHtml(list, allowEdit = false) {
  return list.map(e => {
    const author = memberById(e.user_id);
    return `<div class="evidence-row">
      ${icon(e.url && !e.attachment_id ? 'link' : 'file')}
      <div class="info">
        <b>${esc(e.title)}</b>
        <small>${esc(author?.name || 'Thành viên')}${e.filename ? ' · ' + esc(e.filename) : ''}${e.size ? ' (' + (e.size / 1024).toFixed(1) + ' KB)' : ''}</small>
      </div>
      ${e.attachment_id ? `<a class="icon-button" href="/api/attachment/${e.attachment_id}" download title="Tải xuống">${icon('download')}</a>` : ''}
      ${e.url ? `<a class="icon-button" href="${esc(e.url)}" target="_blank" rel="noopener noreferrer" title="Mở liên kết">${icon('link')}</a>` : ''}
      ${allowEdit && e.user_id === me().id ? btn('Sửa', 'edit-evidence', '', 'small subtle', `data-id="${e.id}"`) : ''}
    </div>`;
  }).join('');
}

function openTaskDetail(id) {
  const t = tasks().find(x => x.id === id);
  if (!t) return;
  modalTaskId = id;
  const owner = memberById(t.assignee);
  const revId = effectiveReviewerId(t);
  const rev = memberById(revId);
  const dep = t.depends_on ? tasks().find(x => x.id === t.depends_on) : null;
  const depBlocked = dep && dep.status !== 'confirmed';
  const unfinishedChildren = !childrenFinished(id);
  const children = childTasks(id);
  const isMine = t.assignee === me().id;
  const isRev = (revId === me().id || isLead()) && (t.assignee !== me().id || members().length === 1);
  const ev = team().evidence.filter(e => e.task_id === id && !e.event_id);
  const events = (team().events || []).filter(e => e.task_id === id);

  let taskActions = '';
  if (['todo', 'changes_requested', 'blocked'].includes(t.status) && (isMine || isLead()) && t.assignee) {
    taskActions += btn('Bắt đầu làm', 'review-quick', 'task', 'primary', `data-id="${id}" data-act="start" ${depBlocked ? 'disabled' : ''}`);
  }
  let submitReason = '';
  if (isMine && editableStatuses.has(t.status)) {
    submitReason = depBlocked ? `Cần chờ việc “${dep.title}” được xác nhận trước khi gửi duyệt.` :
      unfinishedChildren ? 'Cần xác nhận hoặc hủy các việc con trước khi gửi duyệt.' :
      t.status === 'blocked' ? 'Chọn Bắt đầu làm để tiếp tục công việc đang bị chặn trước khi gửi duyệt.' : '';
    taskActions += btn('Gửi duyệt', 'review-quick', 'check', 'primary',
      `data-id="${id}" data-act="submit" ${submitReason ? 'disabled' : ''}`);
  }
  if (t.status === 'in_review' && isRev) {
    taskActions += btn('Xác nhận hoàn thành', 'review-quick', 'check', 'primary', `data-id="${id}" data-act="approve"`) +
      btn('Yêu cầu sửa', 'review-reason', 'chat', '', `data-id="${id}" data-act="return"`);
  }
  if (t.status === 'in_review' && isMine) {
    taskActions += btn('Rút yêu cầu duyệt', 'review-quick', '', '', `data-id="${id}" data-act="withdraw"`);
  }
  if (t.status === 'confirmed' && (isMine || isLead())) {
    taskActions += btn('Mở lại việc', 'review-reason', '', '', `data-id="${id}" data-act="reopen"`);
  }
  if (['todo', 'in_progress', 'changes_requested'].includes(t.status) && (isMine || isLead())) {
    taskActions += btn('Báo bị chặn', 'review-reason', '', '', `data-id="${id}" data-act="block"`);
  }
  if (editableStatuses.has(t.status) && isLead()) {
    taskActions += btn('Hủy việc', 'review-reason', '', 'danger', `data-id="${id}" data-act="cancel"`);
  }

  openDialog(
    t.title,
    'Chi tiết công việc, bằng chứng và lịch sử duyệt',
    `<div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">
      ${statusBadge(t.status)}
      ${reviewBadge(t)}
      ${hierarchyMarkup(t)}
      ${unfinishedChildren ? '<span class="pill warn">Còn việc con chưa hoàn thành</span>' : ''}
      ${depBlocked ? `<span class="pill warn">Chờ xác nhận: ${esc(dep.title)}</span>` : dep ? `<span class="pill teal">Sau việc: ${esc(dep.title)}</span>` : ''}
    </div>
    <div class="task-submit-panel">
      <p>Gửi thành công sẽ chuyển việc sang Chờ duyệt và thông báo cho trưởng nhóm cùng người duyệt ${esc(rev?.name || 'chưa được chỉ định')}.</p>
      ${submitReason ? `<p class="submit-block-reason">${esc(submitReason)}</p>` : ''}
      ${!isMine && editableStatuses.has(t.status) ? `<p>Chỉ ${esc(owner?.name || 'người được giao việc')} có thể gửi duyệt công việc này.</p>` : ''}
      ${t.submitted_at ? `<p>Gửi duyệt gần nhất ${fmtDateTime(t.submitted_at)}${t.due ? ' · ' + (new Date(t.submitted_at.includes('T') ? t.submitted_at : t.submitted_at.replace(' ', 'T') + 'Z') > new Date(t.due + 'T23:59:59') ? 'Gửi trễ hạn' : 'Gửi trước hạn') : ''}</p>` : ''}
      <div class="task-primary-actions">${taskActions}</div>
    </div>
    <p class="detail-description">${esc(t.description || 'Chưa có mô tả chi tiết.')}</p>
    ${t.source_document_id ? `<p><a class="button small" href="/api/source-file/${t.source_document_id}" download>Tải tài liệu nguồn của công việc</a></p>` : ''}
    ${t.source ? `<p style="margin-bottom:14px"><a href="${esc(t.source)}" target="_blank" rel="noopener noreferrer">${icon('link')} Mở tài liệu / Repo gốc của công việc</a></p>` : ''}
    <div class="detail-summary">
      <div>Người phụ trách<strong>${esc(owner?.name || 'Chưa giao')}</strong></div>
      <div>Người duyệt<strong>${esc(rev?.name || '—')}</strong></div>
      <div>Hạn chót<strong>${fmtDate(t.due)}</strong></div>
      <div>Phạm vi<strong>${esc(t.scope || '—')}</strong></div>
    </div>
    <div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:18px">
      ${isLead() && editableStatuses.has(t.status) ? btn('Sửa phân công & chi tiết', 'edit-task', 'settings', 'small', `data-id="${id}"`) : ''}
      ${isLead() ? btn('Xóa công việc', 'delete-task', 'trash', 'small danger', `data-id="${id}"`) : ''}
      ${isLead() && editableStatuses.has(t.status) && t.assignee ? btn('Nhắc việc (In-app)', 'remind', 'bell', 'small subtle', `data-id="${id}"`) : ''}
    </div>

    <div class="detail-section">
      <div class="subtask-heading"><h3>Công việc con (${children.length})</h3>
      ${isLead() && editableStatuses.has(t.status) ? btn('Thêm việc con', 'new-subtask', 'plus', 'small', `data-id="${id}"`) : ''}</div>
      ${children.map(child => `<div class="subtask-row"><button type="button" class="task-title" data-action="detail" data-id="${child.id}">${esc(child.title)}</button>${statusBadge(child.status)}<small>${esc(memberById(child.assignee)?.name || 'Chưa giao')} · ${fmtDate(child.due)}</small></div>`).join('') || '<p class="muted">Chưa có công việc con.</p>'}
    </div>
    <div class="detail-section">
      <div style="display:flex;justify-content:space-between;align-items:center">
        <h3>Bằng chứng (${ev.length})</h3>
        ${isMine && editableStatuses.has(t.status) ? `<button type="button" class="text-button" data-action="new-evidence" data-task="${id}">${icon('plus')}Thêm bằng chứng</button>` : ''}
      </div>
      ${evidenceRowsHtml(ev, true) || '<p class="muted" style="font-size:13px">Chưa có bằng chứng đính kèm.</p>'}
    </div>

    <div class="detail-section">
      <h3>Lịch sử duyệt & Phản hồi (${events.length})</h3>
      ${events.map(e => {
        const evFiles = team().evidence.filter(item => item.event_id === e.id);
        return `<div class="feedback-row">
          <small><strong>${esc(e.name)}</strong> ${eventNames[e.action] || e.action} · ${fmtDateTime(e.created_at)}</small>
          ${e.note ? `<p>${esc(e.note)}</p>` : ''}
          ${evFiles.length ? evidenceRowsHtml(evFiles, true) : ''}
        </div>`;
      }).join('') || '<p class="muted" style="font-size:13px">Chưa có lượt gửi duyệt hoặc phản hồi nào.</p>'}

      ${!isMine ? `
        <details class="details-toggle">
          <summary>+ Gửi phản hồi góp ý (kèm file hoặc link)</summary>
          <form id="feedback-form" data-task="${id}" class="fields" style="margin-top:12px">
            <div class="field full"><label for="fb-note">Nội dung phản hồi</label><textarea id="fb-note" name="Ghi chú" required maxlength="600" style="min-height:72px" placeholder="Góp ý cụ thể để hoàn thiện phần việc…"></textarea></div>
            <div class="field"><label for="fb-link">Link đính kèm (tuỳ chọn)</label><input id="fb-link" name="Link bằng chứng" type="url" placeholder="https://…"></div>
            <div class="field"><label for="fb-file">File đính kèm (≤ 5 MB)</label><input id="fb-file" name="attachment" type="file"></div>
            <div class="field full"><button type="submit" class="button small">Gửi phản hồi</button></div>
          </form>
        </details>` : ''}
    </div>

    <p class="muted">Bằng chứng được lưu riêng. Khi sẵn sàng bàn giao, dùng nút Gửi duyệt ở đầu cửa sổ.</p>`
  );
}

function openReasonDialog(taskId, act) {
  const titles = {
    return: 'Yêu cầu chỉnh sửa',
    block: 'Báo công việc bị chặn',
    reopen: 'Mở lại công việc đã xác nhận',
    cancel: 'Hủy công việc',
  };
  openDialog(
    titles[act] || 'Ghi nhận lý do',
    'Lý do sẽ được lưu vào lịch sử duyệt của nhóm.',
    `<form id="reason-form" data-task="${taskId}" data-act="${act}" class="fields">
      <div class="field full"><label for="rf-note">Lý do cụ thể</label><textarea id="rf-note" name="Ghi chú" required maxlength="600"></textarea></div>
      ${act === 'return' ? `
        <div class="field"><label for="rf-link">Link minh hoạ (tuỳ chọn)</label><input id="rf-link" name="Link bằng chứng" type="url" placeholder="https://…"></div>
        <div class="field"><label for="rf-file">File đính kèm (≤ 5 MB)</label><input id="rf-file" name="attachment" type="file"></div>` : ''}
      <div class="dialog-actions field full">${btn('Để sau', 'close')}<button type="submit" class="button ${act === 'cancel' ? 'danger' : 'primary'}">Xác nhận</button></div>
    </form>`
  );
}

function openEvidenceForm(taskId = '', editId = null) {
  const item = editId ? team().evidence.find(e => e.id === editId) : null;
  const myTasks = tasks().filter(t => t.assignee === me().id && editableStatuses.has(t.status));
  openDialog(
    item ? 'Sửa bằng chứng' : 'Thêm bằng chứng đóng góp',
    item ? 'Tải file mới sẽ tạo phiên bản mới mà không làm hỏng báo cáo cũ.' : 'Gắn link Drive/GitHub hoặc tải file lên máy chủ (tối đa 5 MB).',
    `<form id="evidence-form" data-edit="${item?.id || ''}" data-task="${taskId || ''}" class="fields">
      ${!item ? `<div class="field full"><label for="ef-task">Gắn với công việc</label><select id="ef-task" name="task"><option value="">Đóng góp chung ngoài danh sách việc</option>${myTasks.map(t => `<option value="${t.id}" ${String(t.id) === String(taskId) ? 'selected' : ''}>${esc(t.title)}</option>`).join('')}</select></div>` : ''}
      <div class="field full"><label for="ef-title">Tên bằng chứng</label><input id="ef-title" name="Tên bằng chứng" required maxlength="160" value="${esc(item?.title || '')}" placeholder="Ví dụ: Bản thảo chương 2 hoặc Link PR #12"></div>
      <div class="field full"><label for="ef-url">Link bằng chứng (tuỳ chọn)</label><input id="ef-url" name="Link bằng chứng" type="url" maxlength="1000" value="${esc(item?.url || '')}" placeholder="https://…"></div>
      <div class="field full"><label for="ef-file">${item ? 'Chọn file thay thế (tuỳ chọn)' : 'File đính kèm (tối đa 5 MB)'}</label><input id="ef-file" name="attachment" type="file"></div>
      <div class="dialog-actions field full">${btn('Để sau', 'close')}<button type="submit" class="button primary">${item ? 'Lưu thay đổi' : 'Lưu bằng chứng'}</button></div>
    </form>`
  );
}

function openNewGroupForm() {
  openDialog(
    'Tạo không gian nhóm mới',
    'Bạn sẽ tự động trở thành Trưởng nhóm và nhận link mời thành viên.',
    `<form id="create-team-form" class="fields">
      <div class="field full" style="display:flex;justify-content:flex-end">${btn('Điền mẫu nhanh', 'fill-sample', 'spark', 'small subtle')}</div>
      <div class="field full"><label for="ct-name">Tên nhóm</label><input id="ct-name" name="Tên nhóm" required maxlength="80" placeholder="Ví dụ: ${sampleTeam.name}"></div>
      <div class="field full"><label for="ct-desc">Mục tiêu nhóm</label><input id="ct-desc" name="Mô tả nhóm" maxlength="400" placeholder="Ví dụ: ${sampleTeam.description}"></div>
      <div class="field full"><label for="ct-due">Hạn dự án</label><input id="ct-due" name="Hạn dự án" type="date"></div>
      <div class="field full"><label for="ct-tasks">Danh sách công việc ban đầu (mỗi dòng 1 việc)</label><textarea id="ct-tasks" name="tasks" rows="6" placeholder="${sampleTeam.tasks.join('&#10;')}"></textarea></div>
      <div class="dialog-actions field full">${btn('Để sau', 'close')}<button type="submit" class="button primary">Tạo nhóm</button></div>
    </form>`
  );
}

function openProfileDialog() {
  const u = me();
  openDialog(
    'Hồ sơ & Tài khoản',
    'Quản lý thông tin đăng nhập, ảnh đại diện và phiên làm việc.',
    `<form id="profile-form">
      <div class="profile-editor">
        <div id="avatar-preview">${avatarHtml(u)}</div>
        <div>
          <strong>${esc(u.name)}</strong>
          <p>${esc(u.username)}${u.email ? ' · ' + esc(u.email) : ''}</p>
          <label class="button small" for="pf-avatar">${icon('upload')}Thay ảnh đại diện</label>
          <input class="sr-only" id="pf-avatar" name="avatar" type="file" accept="image/png,image/jpeg,image/webp">
          <small>JPG, PNG, WEBP · tự thu nhỏ 256×256</small>
        </div>
      </div>
      <div class="fields">
        <div class="field"><label for="pf-name">Tên hiển thị</label><input id="pf-name" name="Tên hiển thị" value="${esc(u.name)}" required maxlength="60"></div>
        <div class="field"><label for="pf-email">Email</label><input id="pf-email" name="Email" type="email" value="${esc(u.email || '')}" required maxlength="254"></div>
      </div>
      <label class="remove-avatar"><input type="checkbox" name="removeAvatar"> Dùng chữ viết tắt thay ảnh đại diện</label>
      <details class="password-details">
        <summary>Đổi mật khẩu tài khoản</summary>
        <div class="fields">
          <div class="field full"><label for="pf-cur">Mật khẩu hiện tại</label><input id="pf-cur" name="Mật khẩu hiện tại" type="password" autocomplete="current-password"></div>
          <div class="field"><label for="pf-new">Mật khẩu mới</label><input id="pf-new" name="Mật khẩu mới" type="password" minlength="6" autocomplete="new-password"></div>
          <div class="field"><label for="pf-cnf">Nhập lại mật khẩu mới</label><input id="pf-cnf" name="confirmPassword" type="password" autocomplete="new-password"></div>
        </div>
      </details>
      <div class="dialog-actions">${btn('Đăng xuất', 'logout', 'logout', 'danger')}<button type="submit" class="button primary">Lưu hồ sơ</button></div>
    </form>`
  );
}

function filterProjectFiles(files, policy) {
  const dirs = new Set(policy.ignore_dirs);
  const names = new Set(policy.ignore_names);
  const types = new Set(policy.extensions);
  const rank = f => /readme|requirements?|spec|de[-_ ]?bai|yeu[-_ ]?cau|ban[-_ ]?giao|roadmap|plan/i.test(f.name)
    ? 0 : /\.(md|txt|rst|adoc)$/i.test(f.name) ? 1 : 2;
  const picked = files.map(file => ({
    file, path: file.webkitRelativePath ? file.webkitRelativePath.split('/').slice(1).join('/') : file.name,
  })).filter(({ file, path }) => {
    const parts = path.toLowerCase().split('/');
    const base = parts.at(-1);
    const ext = base.includes('.') ? base.slice(base.lastIndexOf('.')) : '';
    return file.size > 0 && file.size <= policy.max_file_bytes && types.has(ext) && !names.has(base) &&
      !parts.some(p => p.startsWith('.') || dirs.has(p) || /(?:^|[._-])(secrets?|credentials?|service[-_]?account|private[-_]?key|api[-_]?keys?|tokens?)(?:[._-]|$)/i.test(p)) &&
      !/\.(min\.(js|css)|bundle\.js)$/i.test(base);
  }).sort((a, b) => rank(a.file) - rank(b.file) || a.path.localeCompare(b.path));
  const out = [];
  let bytes = 0;
  for (const item of picked) {
    if (out.length >= policy.max_candidates || bytes + item.file.size > policy.max_upload_bytes) break;
    bytes += item.file.size;
    out.push(item);
  }
  return out;
}

function renderAiResult(res, out, reveal = false) {
  aiDraft = res.tasks || [];
  aiSourceIds = res.document_ids || [];
  const canAccept = !team() || isLead();
  out.innerHTML = `<h3 class="ai-result-heading" data-ai-result-title tabindex="-1">Đã có ${aiDraft.length} công việc gợi ý</h3><form id="ai-accept-form" style="margin-top:16px">
    <div class="notice">Bước 1: <strong>${esc(res.scope_model || '—')}</strong> · Bước 2: <strong>${esc(res.model || '—')}</strong> · Đề xuất ${aiDraft.length} công việc.</div>
    ${aiDraft.map((item, idx) => `<label class="suggested-task" style="align-items:flex-start">
      <input type="checkbox" name="chosen" value="${idx}" checked style="margin-top:4px">
      <span><strong>Bước ${idx + 1} · ${esc(item.title)}</strong>${item.description ? `<br><small class="muted">${esc(item.description)}</small>` : ''}
      ${item.source ? `<span class="ai-quote">Nguồn: ${esc(item.source)}${(item.evidence || item.quote) ? ` — “${esc(item.evidence || item.quote)}”` : ''}</span>` : ''}</span>
    </label>`).join('')}
    <label class="sequential-choice"><input type="checkbox" name="sequential" checked> Liên kết theo thứ tự. Bước sau chỉ bắt đầu sau khi bước trước được xác nhận.</label><div class="dialog-actions">${btn('Đóng', 'close')}<button type="submit" class="button primary" ${canAccept ? '' : 'disabled'}>${team() ? 'Tạo các việc đã chọn' : 'Điền vào form tạo nhóm'}</button></div>
  </form>`;
  if (reveal) {
    const heading = out.querySelector('[data-ai-result-title]');
    heading.focus({ preventScroll: true });
    heading.scrollIntoView({ block: 'start', behavior: 'smooth' });
  }
}

function showAiProgress(form, message, buttonLabel) {
  const out = document.getElementById('ai-output');
  if (!out || !form.isConnected) return;
  out.innerHTML = `<div class="notice ai-request-status" role="status"><strong>${esc(message)}</strong><span data-ai-elapsed aria-live="off"></span><small>Hệ thống tự chuyển model dự phòng khi cần. Không cần bấm lại trong lúc đang xử lý.</small></div>`;
  const button = form.querySelector('[type="submit"]');
  if (button) button.textContent = buttonLabel;
  out.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
}

function openAiDialog() {
  modalTaskId = null;
  openDialog(
    'Trợ lý AI gợi ý chia việc (Blue LLM + OpenRouter Backup)',
    'Lọc phạm vi: Decision-1 · File lẻ: Gemini 4 Hydrogen → 3.8/3.7 Flash · Cả folder: Gemini 4 Neon → 3.1 Pro → 3.8 Flash · Backup cuối: OpenRouter 3 model.',
    state.services.ai ? `
      <form id="ai-form" class="fields">
        <div id="ai-saved-sources" class="field full" ${team()?.documents?.length ? '' : 'hidden'}>${sourcePickerMarkup()}</div>
        <div class="field"><label for="ai-files">Chọn đề bài (PDF, Word, TXT, MD, CSV)</label><input id="ai-files" type="file" accept=".txt,.md,.csv,.pdf,.docx" multiple><small>Word .docx và PDF có văn bản, tối đa 5 MiB/tệp và 8 MiB/lượt. PDF scan cần OCR, Word .doc cần lưu thành .docx.</small></div>
        <div class="field"><label for="ai-folder">Hoặc chọn cả folder project</label><input id="ai-folder" type="file" webkitdirectory multiple></div>
        <div class="upload-selection field full" role="status"></div>
        <div class="field full">
          <label for="ai-note">Ghi chú / Ngữ cảnh thêm cho AI (tuỳ chọn)</label>
          <textarea id="ai-note" name="note" maxlength="4000" style="min-height:84px" placeholder="Ví dụ: Chia thành 6 việc cho nhóm 4 sinh viên, tập trung hoàn thiện prototype và báo cáo. Bạn cũng có thể dán trực tiếp đề bài vào đây nếu không tải file."></textarea>
        </div>
        <div class="field full">
          <label for="ai-model">Model sinh việc (để trống sẽ tự chạy chuỗi mặc định + backup)</label>
          <div class="inline-form">
            <select id="ai-model" name="model">
              <option value="">Tự động (Blue LLM → OpenRouter backup)</option>
              ${aiModels.map(m => `<option value="${esc(m.id)}">${esc(m.name || m.id)}</option>`).join('')}
            </select>
            ${btn('Tải danh sách model', 'load-models', 'spark', 'small subtle')}
          </div>
        </div>
        <div class="dialog-actions field full">${btn('Để sau', 'close')}<button type="submit" class="button primary">Phân tích & Gợi ý việc</button></div>
      </form>
      <div id="ai-output"></div>
    ` : '<div class="notice">Máy chủ chưa có <code>BLUE_LLM_KEY</code> hoặc <code>OPENROUTER_API_KEY</code> trong <code>app/.env</code>.</div>'
  );
  const output = document.getElementById('ai-output');
  if (output) {
    const scope = team()?.id || 0;
    api('ai-history?' + new URLSearchParams({ team: scope, kind: 'suggestion' })).then(history => {
      if (output.isConnected && !busy && !document.getElementById('ai-form')?.dataset.analysisStarted && history.items.length) {
        renderAiResult(history.items[0].result, output);
      }
    }).catch(() => {});
  }

}

function sourcePickerMarkup(documents = team()?.documents || []) {
  return `<strong>Tài liệu đã lưu cho đồ án</strong><small>Tích chọn để dùng lại; không cần tải lên lần nữa. Có thể thêm tài liệu mới bên dưới.</small><div class="source-choices">${sourceDocumentsMarkup(true, documents)}</div><p class="source-selection-count" role="status"></p>`;
}

function sourceDocumentsMarkup(choose = false, documents = team()?.documents || []) {
  return documents.map((doc, index) => `<div class="source-document">
    ${choose ? `<input type="checkbox" id="source-${doc.id}" name="source-document" value="${doc.id}" ${doc.active && index < 24 ? 'checked' : ''} aria-label="Dùng ${esc(doc.path)}">` : ''}
    <${choose ? `label class="source-info" for="source-${doc.id}"` : 'div'}><strong>${esc(doc.path)}</strong><small>${Math.ceil(doc.size / 1024)} KiB · ${fmtDateTime(doc.created_at)} · Phiên bản #${doc.id}${doc.active ? '' : ' · Phiên bản trước'}</small></${choose ? 'label' : 'div'}>
    <div class="source-actions"><a href="/api/source-file/${doc.id}" download>Tải lại</a>
    ${!choose && isLead() ? `<button type="button" class="button small danger" data-action="remove-document" data-id="${doc.id}" aria-label="Gỡ ${esc(doc.path)} khỏi kho">Gỡ</button>` : ''}</div>
  </div>`).join('') || '<p class="muted">Đồ án chưa có tài liệu đã lưu.</p>';
}

function openWorkflowOrder() {
  const ids = tasks().filter(task => task.status !== 'cancelled').map(task => task.id);
  modalTaskId = null;
  openDialog('Sắp xếp quy trình thực hiện', 'Xếp từ bước đầu đến bước cuối. Lưu sẽ nối mỗi bước với bước trước và đưa các việc trong danh sách về cùng một cấp.',
    `<form id="workflow-form"><input id="workflow-ids" type="hidden" name="task_ids" value="${esc(JSON.stringify(ids))}">
    <label class="field">Tài liệu chung cho các bước chưa gắn nguồn<select id="workflow-source" name="source_document_id"><option value="">Giữ tài liệu từng việc</option>${(team()?.documents || []).filter(doc => doc.active).map(doc => `<option value="${doc.id}">${esc(doc.path)}</option>`).join('')}</select></label>
    <div id="workflow-rows"></div><div class="dialog-actions">${btn('Để sau', 'close')}
    <button type="submit" class="button primary">Lưu thứ tự và phụ thuộc</button></div></form>`);
  renderWorkflowRows(document.getElementById('workflow-form'));
}

function renderWorkflowRows(form) {
  const ids = JSON.parse(form.querySelector('#workflow-ids').value);
  form.querySelector('#workflow-rows').innerHTML = ids.map((id, index) => {
    const task = tasks().find(task => task.id === id);
    return task ? `<div class="source-document"><span class="pill">Bước ${index + 1}</span>
      <div><strong>${esc(task.title)}</strong><small>${statusNames[task.status]}</small></div>
      <button type="button" class="button small" data-action="move-step" data-index="${index}" data-direction="-1" ${index === 0 ? 'disabled' : ''} aria-label="Đưa bước ${index + 1} lên">↑</button>
      <button type="button" class="button small" data-action="move-step" data-index="${index}" data-direction="1" ${index === ids.length - 1 ? 'disabled' : ''} aria-label="Đưa bước ${index + 1} xuống">↓</button></div>` : '';
  }).join('');
}

function documentsView() {
  return pageHead('Tài liệu đồ án', 'Đề bài, yêu cầu và các phiên bản tài liệu được lưu cùng nhóm.',
    btn('Thêm tài liệu', 'upload-documents', 'upload', 'primary')) +
    `<section class="panel source-library"><div class="panel-header"><h2>${team()?.documents?.length || 0} tài liệu</h2>
    ${btn('Chia việc từ tài liệu', 'ai', 'spark', 'small')}</div><div class="source-list">${sourceDocumentsMarkup()}</div></section>`;
}

function openDocumentsDialog() {
  modalTaskId = null;
  openDialog('Thêm tài liệu đồ án', 'Tài liệu được lưu trước khi phân tích AI. Tệp trùng nội dung được dùng lại, tệp thay đổi tạo phiên bản mới.',
    `<form id="documents-form" class="fields">
      <div class="field"><label for="project-files">Chọn PDF, Word, TXT, MD, CSV</label><input id="project-files" type="file" accept=".pdf,.docx,.txt,.md,.csv" multiple></div>
      <div class="field"><label for="project-folder">Hoặc chọn folder dự án</label><input id="project-folder" type="file" webkitdirectory multiple></div>
      <div class="upload-selection field full" role="status"></div>
      <p class="field full">Tệp lẻ tối đa 5 MiB mỗi PDF/Word, 8 MiB/lượt. Folder được lọc tệp và thông tin nhạy cảm theo giới hạn của ứng dụng.</p>
      <div class="dialog-actions field full">${btn('Để sau', 'close')}<button class="button primary" type="submit">Lưu tài liệu</button></div>
    </form>`);
}

async function readSourceSelection(fileInput, folderInput) {
  const folder = [...(folderInput?.files || [])];
  const single = [...(fileInput?.files || [])];
  if (folder.length && single.length) throw new Error('Bạn đang chọn cả tệp lẻ và folder. Hãy lưu từng lượt: chọn tệp lẻ hoặc folder để áp dụng đúng giới hạn dung lượng.');
  const project = folder.length > 0;
  const picked = project ? filterProjectFiles(folder, state.services.project_upload) : single.map(file => ({ file }));
  if (project && !picked.length) throw new Error('Folder chưa có file phù hợp sau khi lọc.');
  if (!project && single.length > 12) throw new Error('Chọn tối đa 12 file.');
  if (!project && single.reduce((sum, file) => sum + file.size, 0) > 8 * 1024 * 1024) throw new Error('Tổng dung lượng tối đa 8 MiB.');
  const files = [];
  for (const item of picked) {
    const limit = project ? state.services.project_upload.max_file_bytes :
      /\.(pdf|docx)$/i.test(item.file.name) ? 5 * 1024 * 1024 : 64 * 1024;
    const encoded = await encodedFile(item.file, limit);
    files.push(project ? { path: item.path, body: encoded.body } : encoded);
  }
  return { files, project };
}

function updateUploadSelection(form) {
  const count = form.querySelector('.source-selection-count');
  if (count) count.textContent = `Đang chọn ${form.querySelectorAll('[name="source-document"]:checked').length}/24 tài liệu đã lưu.`;
  const preview = form.querySelector('.upload-selection');
  if (!preview) return;
  const inputs = [...form.querySelectorAll('input[type="file"]')];
  const selected = inputs.flatMap(input => [...input.files]);
  if (!selected.length) {
    preview.textContent = form.id === 'ai-form' ? 'Chưa chọn tệp mới. Bạn có thể dùng tài liệu đã lưu ở trên.' : 'Chưa chọn tài liệu mới.';
    return;
  }
  const folderInput = inputs.find(input => input.hasAttribute('webkitdirectory'));
  const folder = [...(folderInput?.files || [])];
  const both = folder.length && selected.length > folder.length;
  const picked = folder.length && !both ? filterProjectFiles(folder, state.services.project_upload) : selected.map(file => ({ file }));
  preview.innerHTML = `<strong>${both ? 'Đang chọn cả tệp lẻ và folder; hãy tải từng lượt.' : folder.length ? `Folder: ${picked.length}/${selected.length} tệp phù hợp để lưu.` : `${selected.length} tệp mới đã chọn.`}</strong>
    <ul>${picked.slice(0, 5).map(item => `<li>${esc(item.path || item.file.name)}</li>`).join('')}</ul>
    ${picked.length > 5 ? `<span>Và ${picked.length - 5} tệp khác.</span>` : ''}`;
}

async function runAction(fn) {
  if (busy) return;
  busy = true;
  let finishAction;
  actionDone = new Promise(resolve => { finishAction = resolve; });
  try { await fn(); }
  catch (err) {
    const inline = document.getElementById('signin-error');
    if (inline) inline.textContent = err.message;
    else toast(err.message || 'Thao tác thất bại.', true);
  } finally {
    busy = false;
    finishAction();
  }
}

document.addEventListener('click', event => {
  const el = event.target.closest('[data-action]');
  if (!el) return;
  const { action, id } = el.dataset;
  runAction(async () => {
    switch (action) {
      case 'delete-task': openTaskDeletion([Number(id)]); break;
      case 'delete-selected-tasks': openTaskDeletion([...selectedTaskIds]); break;
      case 'delete-all-tasks': openTaskDeletion(tasks().map(task => task.id), true); break;
      case 'clear-task-selection': selectedTaskIds.clear(); updateTaskSelectionUI(); break;
      case 'confirm-delete-tasks': {
        const result = await api('tasks-delete', { team: team().id, task_ids: JSON.parse(el.dataset.ids), all: el.dataset.all === 'true' });
        selectedTaskIds.clear();
        coordination = null;
        modalTaskId = null;
        dialog.close();
        await refresh();
        toast(`Đã xóa ${result.deleted} công việc${result.links_updated ? ` và cập nhật ${result.links_updated} việc liên quan` : ''}.`);
        break;
      }
      case 'workflow-order': openWorkflowOrder(); break;
      case 'move-step': {
        const form = document.getElementById('workflow-form');
        const input = form.querySelector('#workflow-ids');
        const ids = JSON.parse(input.value);
        const index = Number(el.dataset.index);
        const target = index + Number(el.dataset.direction);
        if (target < 0 || target >= ids.length) break;
        [ids[index], ids[target]] = [ids[target], ids[index]];
        input.value = JSON.stringify(ids);
        renderWorkflowRows(form);
        rememberDraft(form);
        break;
      }
      case 'upload-documents': openDocumentsDialog(); break;
      case 'remove-document': {
        const doc = team()?.documents?.find(doc => doc.id === Number(id));
        if (doc) openConfirmDialog('Gỡ tài liệu khỏi kho', `Gỡ “${doc.path}” khỏi danh sách và nguồn dùng cho AI? Các việc cũ vẫn giữ bản nguồn để xem lại. Tải lại cùng file sẽ khôi phục tài liệu.`, 'confirm-remove-document', `data-id="${doc.id}"`);
        break;
      }
      case 'confirm-remove-document':
        await api('document-remove', { team: team().id, document: Number(id) });
        dialog.close();
        await refresh();
        toast('Đã gỡ tài liệu khỏi kho. Nguồn của các việc cũ vẫn được giữ.');
        break;
      case 'coordinate': {
        if (!team() || coordinating) break;
        const selectedTeam = team().id;
        const taskKey = coordinationKey();
        coordinating = true;
        render();
        try {
          const result = await api('coordinate', { team: selectedTeam });
          coordination = { team: selectedTeam, taskKey, result };
        } finally {
          coordinating = false;
          render();
        }
        break;
      }
      case 'auth-mode':
        authMode = el.dataset.mode;
        renderLogin();
        break;
      case 'nav':
        selectedTaskIds.clear();
        view = el.dataset.view;
        tab = 'all';
        search = '';
        filterStatus = '';
        filterUser = '';
        document.getElementById('sidebar').classList.remove('open');
        render();
        break;
      case 'tab':
        selectedTaskIds.clear();
        tab = el.dataset.tab;
        render();
        break;
      case 'display':
        displayMode = displayMode === 'list' ? 'board' : 'list';
        render();
        break;
      case 'menu':
        document.getElementById('sidebar').classList.toggle('open');
        break;
      case 'close':
        saveOpenDrafts();
        modalTaskId = null;
        dialog.close();
        break;
      case 'new-task':
        openTaskForm();
        break;
      case 'new-subtask':
        openTaskForm(null, Number(id));
        break;
      case 'calendar-prev':
      case 'calendar-next':
        calendarMonth = new Date(calendarMonth.getFullYear(), calendarMonth.getMonth() + (action === 'calendar-next' ? 1 : -1), 1);
        render();
        break;
      case 'calendar-today':
        calendarMonth = new Date(new Date().getFullYear(), new Date().getMonth(), 1);
        render();
        break;
      case 'edit-task':
        openTaskForm(Number(id));
        break;
      case 'detail':
        openTaskDetail(Number(id));
        break;
      case 'new-evidence':
        openEvidenceForm(el.dataset.task || '');
        break;
      case 'edit-evidence':
        openEvidenceForm('', Number(id));
        break;
      case 'new-group':
        openNewGroupForm();
        break;
      case 'fill-sample': {
        const f = document.getElementById('create-team-form');
        if (f) {
          if (!f.elements['Tên nhóm'].value.trim()) f.elements['Tên nhóm'].value = sampleTeam.name;
          if (!f.elements['Mô tả nhóm'].value.trim()) f.elements['Mô tả nhóm'].value = sampleTeam.description;
          if (!f.elements['tasks'].value.trim()) f.elements['tasks'].value = sampleTeam.tasks.join('\n');
        }
        break;
      }
      case 'profile':
        openProfileDialog();
        break;
      case 'logout':
        await Promise.all([...dialog.querySelectorAll('form')].map(saveDraft));
        await api('logout', {});
        coordination = null;
        aiDraft = [];
        dialog.close();
        selectTeam(null);
        modalTaskId = null;
        await refresh();
        toast('Đã đăng xuất.');
        break;
      case 'review-quick':
        { const action = el.dataset.act;
        await api('review', { team: team().id, task: Number(id), action: el.dataset.act });
        await refresh();
        toast(action === 'submit' ? 'Đã gửi duyệt thành công. Trưởng nhóm và người duyệt đã nhận thông báo.' : 'Đã cập nhật trạng thái công việc.');
        }
        break;
      case 'review-reason':
        openReasonDialog(Number(id), el.dataset.act);
        break;
      case 'remind':
        await api('remind', { team: team().id, task: Number(id) });
        await refresh();
        toast('Đã gửi nhắc việc trong app.');
        break;
      case 'copy-invite': {
        const input = document.getElementById('invite-url');
        await navigator.clipboard.writeText(input.value);
        toast('Đã sao chép link mời nhóm.');
        break;
      }
      case 'transfer-lead':
        openConfirmDialog('Chuyển quyền Trưởng nhóm', 'Chuyển quyền Trưởng nhóm cho thành viên này? Bạn sẽ trở thành Thành viên thường.', 'confirm-transfer-lead', `data-id="${id}"`, false);
        break;
      case 'confirm-transfer-lead':
        await api('membership', { team: team().id, action: 'transfer', user: Number(id) });
        dialog.close();
        await refresh();
        toast('Đã chuyển quyền Trưởng nhóm.');
        break;
      case 'remove-member':
        openConfirmDialog('Mời thành viên ra khỏi nhóm', 'Xác nhận mời thành viên này ra khỏi nhóm và lưu checkpoint bàn giao?', 'confirm-remove-member', `data-id="${id}"`, true);
        break;
      case 'confirm-remove-member':
        await api('membership', { team: team().id, action: 'remove', user: Number(id) });
        dialog.close();
        await refresh();
        toast('Đã mời thành viên ra và lưu biên bản bàn giao.');
        break;
      case 'leave-team':
        openConfirmDialog('Rời khỏi nhóm', 'Bạn có chắc muốn rời nhóm hiện tại? Việc chưa xác nhận sẽ được chuyển sang Bàn giao.', 'confirm-leave-team', '', true);
        break;
      case 'confirm-leave-team':
        await api('membership', { team: team().id, action: 'leave' });
        dialog.close();
        selectTeam(null);
        await refresh();
        toast('Bạn đã rời nhóm.');
        break;
      case 'delete-team':
        openConfirmDialog('Xóa nhóm vĩnh viễn', `Xóa nhóm “${team().name}” cùng toàn bộ công việc, bằng chứng và báo cáo? Hành động này không thể hoàn tác.`, 'confirm-delete-team', '', true);
        break;
      case 'confirm-delete-team':
        await api('team-delete', { team: team().id });
        dialog.close();
        selectTeam(null);
        view = 'overview';
        await refresh();
        toast('Đã xóa nhóm.');
        break;
      case 'send-report':
        await api('report', { team: team().id });
        await refresh();
        toast('Đã chốt phiên bản bảng đóng góp và gửi nhóm xác nhận.');
        break;
      case 'confirm-report':
        await api('report-vote', { team: team().id, version: team().report.version, decision: 'confirm' });
        await refresh();
        toast('Đã xác nhận bảng đóng góp.');
        break;
      case 'print':
        window.print();
        break;
      case 'read-one':
        await api('notification-read', { id: Number(id) });
        await refresh();
        break;
      case 'read-all':
        await api('notification-read', { all: true });
        await refresh();
        toast('Đã đánh dấu tất cả thông báo là đã đọc.');
        break;
      case 'ai':
        openAiDialog();
        break;
      case 'load-models': {
        const res = await api('models');
        aiModels = res.models || [];
        const sel = document.getElementById('ai-model');
        if (sel) {
          const selectedModel = sel.value;
          sel.innerHTML = '<option value="">Mặc định (tự dự phòng 3 model)</option>' +
            aiModels.map(m => `<option value="${esc(m.id)}">${esc(m.name || m.id)}</option>`).join('');
          if (selectedModel && ![...sel.options].some(option => option.value === selectedModel)) sel.add(new Option(selectedModel, selectedModel));
          sel.value = selectedModel;
        }
        toast(`Đã tải ${aiModels.length} model.`);
        break;
      }
      case 'export': {
        const blob = new Blob([JSON.stringify({ exportedAt: new Date().toISOString(), team: team() }, null, 2)], { type: 'application/json' });
        const a = document.createElement('a');
        a.href = URL.createObjectURL(blob);
        a.download = `TeamPulse_${team().id}.json`;
        a.click();
        URL.revokeObjectURL(a.href);
        toast('Đã xuất file JSON của nhóm.');
        break;
      }
    }
  });
});

document.addEventListener('submit', async event => {
  const form = event.target;
  if (!form.id) return;
  event.preventDefault();
  const submitBtn = form.querySelector('[type="submit"]');
  const submitLabel = submitBtn?.textContent;
  let aiTimer;
  if (form.id === 'ai-form') {
    if (form.dataset.submitting === 'true') return;
    form.dataset.submitting = 'true';
    form.dataset.analysisStarted = 'true';
    form.setAttribute('aria-busy', 'true');
    if (submitBtn) submitBtn.disabled = true;
    showAiProgress(form, 'Đang chuẩn bị tài liệu và chờ thao tác trước hoàn tất…', 'Đang chuẩn bị…');
    await draftRestores.get(form);
    while (busy) await actionDone;
    if (!form.isConnected || !dialog.open) {
      form.dataset.submitting = 'false';
      form.setAttribute('aria-busy', 'false');
      if (submitBtn?.isConnected) { submitBtn.disabled = false; submitBtn.textContent = submitLabel; }
      return;
    }
    const started = Date.now();
    aiTimer = setInterval(() => {
      const elapsed = document.getElementById('ai-output')?.querySelector('[data-ai-elapsed]');
      if (elapsed && form.isConnected) elapsed.textContent = `Đã chờ ${Math.floor((Date.now() - started) / 1000)} giây.`;
    }, 1000);
  }
  const fd = new FormData(form);
  const val = k => String(fd.get(k) || '').trim();
  runAction(async () => {
    if (submitBtn) submitBtn.disabled = true;
    try {
      if (form.id === 'auth-form') {
        const mode = form.dataset.mode;
        const payload = { 'Tài khoản': val('Tài khoản'), 'Mật khẩu': val('Mật khẩu') };
        if (mode === 'register') {
          payload['Tên hiển thị'] = val('Tên hiển thị');
          payload['Email'] = val('Email');
        }
        await api(mode, payload);
        await refresh();
        toast(mode === 'register' ? 'Đã tạo tài khoản và đăng nhập.' : 'Đăng nhập thành công.');
      } else if (form.id === 'join-form') {
        const joined = await api('join', { invite: inviteCode, role: val('role') });
        selectTeam(joined.team);
        await refresh();
        toast('Đã tham gia nhóm.');
      } else if (form.id === 'create-team-form') {
        const lines = val('tasks').split(/\r?\n/).map(s => s.trim()).filter(Boolean)
          .map(title => ({ title, description: aiDescriptions.get(title) || '',
            source_document_id: aiSourceByTitle.get(title) || null }));
        const res = await api('teams', {
          'Tên nhóm': val('Tên nhóm'),
          'Mô tả nhóm': val('Mô tả nhóm'),
          'Hạn dự án': val('Hạn dự án'),
          document_ids: team() ? [] : aiSourceIds,
          sequential: aiSequential,
          tasks: lines,
        });
        aiDescriptions.clear();
        aiSourceByTitle.clear();
        aiSourceIds = [];
        aiSequential = false;
        dialog.close();
        selectTeam(res.team);
        view = 'overview';
        await refresh();
        toast('Đã tạo nhóm mới. Bạn là Trưởng nhóm.');
      } else if (form.id === 'task-form') {
        const editId = form.dataset.id ? Number(form.dataset.id) : null;
        const payload = {
          team: team().id,
          'Tên việc': val('Tên việc'),
          'Mô tả': val('Mô tả'),
          'Phạm vi': val('Phạm vi'),
          'Hạn chót': val('Hạn chót'),
          'Link tài liệu': val('Link tài liệu'),
          assignee: val('assignee') ? Number(val('assignee')) : null,
          reviewer: val('reviewer') ? Number(val('reviewer')) : null,
          depends_on: val('depends_on') ? Number(val('depends_on')) : null,
          parent_id: val('parent_id') ? Number(val('parent_id')) : null,
          source_document_id: val('source_document_id') ? Number(val('source_document_id')) : null,
        };
        if (editId) {
          payload.task = editId;
          await api('task-details', payload);
        } else {
          await api('tasks', payload);
        }
        dialog.close();
        await refresh();
        toast(editId ? 'Đã lưu thay đổi công việc.' : 'Đã tạo công việc mới.');
      } else if (form.id === 'evidence-form') {
        const editId = form.dataset.edit ? Number(form.dataset.edit) : null;
        const file = await encodedFile(form.elements.attachment?.files?.[0]);
        const payload = {
          team: team().id,
          'Tên bằng chứng': val('Tên bằng chứng'),
          'Link bằng chứng': val('Link bằng chứng'),
          file,
        };
        if (editId) {
          payload.evidence = editId;
          await api('evidence-edit', payload);
        } else {
          payload.task = val('task') ? Number(val('task')) : null;
          await api('evidence', payload);
        }
        dialog.close();
        await refresh();
        toast(editId ? 'Đã cập nhật bằng chứng.' : 'Đã lưu bằng chứng.');
      } else if (form.id === 'feedback-form') {
        const file = await encodedFile(form.elements.attachment?.files?.[0]);
        await api('review', {
          team: team().id,
          task: Number(form.dataset.task),
          action: 'feedback',
          'Ghi chú': val('Ghi chú'),
          'Link bằng chứng': val('Link bằng chứng'),
          file,
        });
        await refresh();
        toast('Đã gửi phản hồi.');
      } else if (form.id === 'reason-form') {
        const file = form.elements.attachment ? await encodedFile(form.elements.attachment.files?.[0]) : null;
        await api('review', {
          team: team().id,
          task: Number(form.dataset.task),
          action: form.dataset.act,
          'Ghi chú': val('Ghi chú'),
          'Link bằng chứng': val('Link bằng chứng'),
          file,
        });
        await refresh();
        toast('Đã cập nhật trạng thái công việc.');
      } else if (form.id === 'object-report-form') {
        await api('report-vote', {
          team: team().id,
          version: team().report.version,
          decision: 'object',
          'Lý do': val('Lý do'),
        });
        await refresh();
        toast('Đã gửi ý kiến không đồng thuận (ẩn danh).');
      } else if (form.id === 'group-settings-form') {
        await api('team-settings', {
          team: team().id,
          'Tên nhóm': val('Tên nhóm'),
          'Mô tả nhóm': val('Mô tả nhóm'),
          'Hạn dự án': val('Hạn dự án'),
        });
        await refresh();
        toast('Đã lưu thông tin nhóm.');
      } else if (form.id === 'profile-form') {
        const newPw = val('Mật khẩu mới');
        if (newPw && newPw !== val('confirmPassword')) throw new Error('Hai lần nhập mật khẩu mới chưa khớp.');
        const payload = {
          'Tên hiển thị': val('Tên hiển thị'),
          Email: val('Email'),
          remove_avatar: fd.has('removeAvatar'),
        };
        if (newPw) {
          payload['Mật khẩu hiện tại'] = val('Mật khẩu hiện tại');
          payload['Mật khẩu mới'] = newPw;
        }
        const photoFile = form.elements.avatar?.files?.[0];
        if (photoFile && !payload.remove_avatar) {
          payload.avatar = await avatarFromFile(photoFile);
        }
        await api('profile', payload);
        dialog.close();
        await refresh();
        toast('Đã cập nhật hồ sơ.');
      } else if (form.id === 'workflow-form') {
        await api('workflow-order', { team: team().id, task_ids: JSON.parse(val('task_ids')),
          source_document_id: val('source_document_id') ? Number(val('source_document_id')) : null });
        dialog.close();
        await refresh();
        toast('Đã lưu quy trình theo thứ tự thực hiện.');
      } else if (form.id === 'documents-form') {
        const selection = await readSourceSelection(form.querySelector('#project-files'), form.querySelector('#project-folder'));
        if (!selection.files.length) throw new Error('Chọn tài liệu hoặc folder cần lưu.');
        const result = await api('documents', { team: team()?.id || 0, ...selection });
        dialog.close();
        await refresh();
        toast(`Đã lưu ${result.document_ids.length} tài liệu cho đồ án.`);
      } else if (form.id === 'ai-form') {

        const selection = await readSourceSelection(form.querySelector('#ai-files'), form.querySelector('#ai-folder'));
        const selected = [...form.querySelectorAll('[name="source-document"]:checked')].map(input => Number(input.value));
        if (selected.length > 24) throw new Error('AI đọc tối đa 24 tài liệu/lượt. Hãy bỏ chọn bớt tài liệu.');
        let documentIds = selected;
        const note = val('note');
        const out = document.getElementById('ai-output');
        if (!selection.files.length && !documentIds.length && !note) throw new Error('Chọn tài liệu đã lưu, thêm tệp hoặc nhập ghi chú.');
        let res;
        let documentsSaved = documentIds.length > 0;
        try {
          if (selection.files.length) {
            showAiProgress(form, 'Đang lưu tài liệu vào đồ án…', 'Đang lưu tài liệu…');
            const saved = await api('documents', { team: team()?.id || 0, ...selection });
            documentIds = [...new Set([...selected, ...saved.document_ids])];
            documentsSaved = true;
            if (team()) team().documents = saved.documents;
            const picker = form.querySelector('#ai-saved-sources');
            picker.hidden = false;
            picker.innerHTML = sourcePickerMarkup(saved.documents);
            picker.querySelectorAll('[name="source-document"]').forEach(input => { input.checked = documentIds.includes(Number(input.value)); });
            form.querySelectorAll('input[type="file"]').forEach(input => { input.value = ''; });
            updateUploadSelection(form);
            rememberDraft(form);
            if (documentIds.length > 24) throw new Error(`Đã lưu đủ tài liệu. Đang chọn ${documentIds.length} tài liệu; hãy bỏ chọn còn tối đa 24 tài liệu rồi bấm phân tích lại.`);
          }
          showAiProgress(form, documentIds.length ? `Tài liệu đã lưu. AI đang phân tích ${documentIds.length} tài liệu đã chọn…` : 'AI đang phân tích ghi chú của bạn…', 'Đang phân tích…');
          res = await api('suggest', { team: team()?.id || null, model: val('model'), document_ids: documentIds, note });
        } catch (error) {
          out.innerHTML = `<div class="notice">${documentsSaved ? 'Tài liệu đã lưu vẫn được giữ trong kho đồ án.' : 'Chưa hoàn tất lưu tài liệu.'} ${esc(error.message)}</div>`;
          out.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
          throw error;
        }

        renderAiResult(res, out, true);
      } else if (form.id === 'ai-accept-form') {
        const chosen = fd.getAll('chosen').map(Number).map(i => aiDraft[i]).filter(Boolean);
        if (!chosen.length) throw new Error('Chọn ít nhất một công việc.');
        if (!team()) {
          chosen.forEach(x => {
            if (x.description) aiDescriptions.set(x.title, x.description);
            if (x.source_document_id) aiSourceByTitle.set(x.title, x.source_document_id);
          });
          aiSequential = fd.has('sequential');
          openNewGroupForm();
          const ta = document.getElementById('ct-tasks');
          ta.value = chosen.map(x => x.title).join('\n');
          rememberDraft(ta.form);
          toast(`Đã điền ${chosen.length} việc từ AI vào form tạo nhóm.`);
        } else {
          await api('tasks-batch', { team: team().id, sequential: fd.has('sequential'), tasks: chosen.map(x => ({ title: x.title, description: x.description || '', source_document_id: x.source_document_id || null })) });
          dialog.close();
          view = 'tasks';
          await refresh();
          toast(`Đã tạo ${chosen.length} công việc từ gợi ý AI.`);
        }
      }
      if (form.id !== 'ai-form') await discardDraft(form);
    } catch (error) {
      if (form.id === 'ai-form') {
        const out = document.getElementById('ai-output');
        if (out?.querySelector('.ai-request-status')) {
          out.innerHTML = `<div class="notice" role="alert">${esc(error.message)}</div>`;
          out.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
        }
      }
      throw error;
    } finally {
      clearInterval(aiTimer);
      if (form.id === 'ai-form') {
        form.dataset.submitting = 'false';
        form.setAttribute('aria-busy', 'false');
        if (submitBtn?.isConnected) submitBtn.textContent = submitLabel;
      }
      if (submitBtn?.isConnected) submitBtn.disabled = false;
    }
  });
});

document.addEventListener('change', event => {
  const el = event.target;
  if (el.matches('[data-task-select]')) {
    if (isLead()) { if (el.checked) selectedTaskIds.add(Number(el.value)); else selectedTaskIds.delete(Number(el.value)); }
    updateTaskSelectionUI();
    return;
  }
  if (el.matches('[data-task-select-all]')) {
    if (isLead()) document.querySelectorAll('[data-task-select]').forEach(input => { if (el.checked) selectedTaskIds.add(Number(input.value)); else selectedTaskIds.delete(Number(input.value)); });
    updateTaskSelectionUI();
    return;
  }
  if (el.name === 'source-document' && el.checked && el.form.querySelectorAll('[name="source-document"]:checked').length > 24) {
    el.checked = false;
    toast('AI đọc tối đa 24 tài liệu mỗi lượt. Hãy bỏ chọn một tài liệu trước.', true);
  }
  if (el.form && (el.name === 'source-document' || el.type === 'file')) updateUploadSelection(el.form);
  if (el.form) rememberDraft(el.form);
  if (el.id === 'project-select' && el.value) {
    selectTeam(el.value);
    tab = 'all';
    filterStatus = '';
    filterUser = '';
    search = '';
    runAction(() => refresh());
  } else if (el.id === 'filter-status') {
    filterStatus = el.value;
    render();
  } else if (el.id === 'filter-user') {
    filterUser = el.value;
    render();
  } else if (el.id === 'pf-avatar' && el.files.length) {
    avatarFromFile(el.files[0]).then(photo => {
      document.getElementById('avatar-preview').innerHTML = `<span class="avatar has-photo"><img src="${photo}" alt="Ảnh đại diện mới"></span>`;
    }).catch(err => { el.value = ''; toast(err.message, true); });
  }
});

document.addEventListener('input', event => {
  if (event.target.form) rememberDraft(event.target.form);
  if (event.target.id === 'search') {
    search = event.target.value;
    clearTimeout(searchTimer);
    searchTimer = setTimeout(() => {
      if (!['tasks', 'calendar', 'reviews'].includes(view)) view = 'tasks';
      const pos = event.target.selectionStart;
      render();
      const next = document.getElementById('search');
      if (next) { next.focus(); next.setSelectionRange(pos, pos); }
    }, 180);
  }
});

document.addEventListener('keydown', event => {
  if (event.key === '/' && !['INPUT', 'TEXTAREA', 'SELECT'].includes(document.activeElement.tagName) && !dialog.open) {
    const input = document.getElementById('search');
    if (input) { event.preventDefault(); input.focus(); }
  }
});

dialog.addEventListener('click', event => {
  if (event.target === dialog) {
    const r = dialog.getBoundingClientRect();
    if (event.clientX < r.left || event.clientX > r.right || event.clientY < r.top || event.clientY > r.bottom) {
      modalTaskId = null;
      dialog.close();
    }
  }
});
dialog.addEventListener('cancel', saveOpenDrafts);
window.addEventListener('pagehide', () => {
  for (const form of document.querySelectorAll('form')) {
    const info = draftInfo(form);
    if (!info) continue;
    try { localStorage.setItem(info.storage, JSON.stringify({ fields: draftFields(form), updated: Date.now() })); } catch {}
  }
});

let lastStateJson = '';

setInterval(async () => {
  if (polling || busy || dialog.open || document.hidden || !state?.user || !team()) return;
  if (['INPUT', 'TEXTAREA', 'SELECT'].includes(document.activeElement?.tagName)) return;
  if (view === 'settings' || document.querySelector('#object-report-form textarea')?.value.trim()) return;
  polling = true;
  try {
    const next = await readState();
    const nextJson = JSON.stringify(next);
    if (nextJson !== lastStateJson || reviewClockKey !== currentReviewClockKey()) {
      lastStateJson = nextJson;
      state = next;
      render();
    }
  } catch {}
  finally { polling = false; }
}, 4000);

runAction(() => refresh());
