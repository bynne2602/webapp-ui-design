#!/usr/bin/env node
// npx github:bynne2602/webapp-ui-design init [--global] [--target claude,agents,cursor,copilot,gemini,windsurf|all] [--dir .] [--home <path>]
// Chép skill/ vào dự án (hoặc ~/.claude/skills với --global) và ghi scripts/.uid-home trỏ về thư mục dữ liệu (catalog + engine).
// Khi chạy qua npx, package nằm trong cache tạm nên dữ liệu được chép ra ~/.webapp-ui-design để không mất khi cache bị dọn.
'use strict';
const fs = require('fs');
const path = require('path');
const os = require('os');
const { spawnSync } = require('child_process');

const VERSION = require('../package.json').version;
const STABLE_HOME = path.join(os.homedir(), '.webapp-ui-design');
const HOME_ITEMS = ['skill', 'engine', 'taxonomy', 'schemas', 'catalog', 'tokens', 'references', 'adapters', 'tools', 'pyproject.toml', 'package.json', 'LICENSE', 'LICENSE-CONTENT.md', 'README.md', 'CHANGELOG.md'];

const PKG = path.resolve(__dirname, '..');
const TARGETS = {
  claude: '.claude/skills/webapp-ui-design',
  agents: '.agents/skills/webapp-ui-design',
};
const RULE_FILES = {
  cursor: '.cursor/rules/webapp-ui-design.mdc',
  copilot: '.github/copilot-instructions.md',
  gemini: 'GEMINI.md',
  windsurf: '.windsurf/rules/webapp-ui-design.md',
};

function help() {
  console.log(`webapp-ui-design ${VERSION} — bộ quy chuẩn thiết kế UI cho AI agent

  npx github:bynne2602/webapp-ui-design init             cài vào dự án hiện tại (.claude/skills)
  npx github:bynne2602/webapp-ui-design init --global    cài cho mọi dự án (~/.claude/skills, ~/.agents/skills)
  npx github:bynne2602/webapp-ui-design init --target all  thêm rule cho Cursor, Copilot, Gemini, Windsurf
  npx github:bynne2602/webapp-ui-design doctor            kiểm Python + engine uid (không bắt buộc)

Tuỳ chọn:
  --target  claude,agents,cursor,copilot,gemini,windsurf hoặc all (mặc định: claude; --global: claude,agents)
  --dir     thư mục dự án (mặc định: thư mục hiện tại)
  --home    thư mục dữ liệu catalog + engine (mặc định: ~/.webapp-ui-design khi chạy qua npx)
  --force   ghi đè bản đã cài`);
}

function arg(name, def) {
  const i = process.argv.indexOf(`--${name}`);
  return i > -1 ? process.argv[i + 1] : def;
}

function copyDir(src, dest, rewrite) {
  fs.mkdirSync(dest, { recursive: true });
  for (const e of fs.readdirSync(src, { withFileTypes: true })) {
    const s = path.join(src, e.name), d = path.join(dest, e.name);
    if (e.isDirectory()) copyDir(s, d, rewrite);
    else {
      let buf = fs.readFileSync(s);
      if (/\.(md|cmd)$|^uid$/.test(e.name)) {
        let t = buf.toString('utf8');
        for (const [a, b] of Object.entries(rewrite)) t = t.split(a).join(b);
        buf = Buffer.from(t, 'utf8');
      }
      fs.writeFileSync(d, buf);
      if (e.name === 'uid') fs.chmodSync(d, 0o755);
    }
  }
}

function findPython() {
  for (const py of [process.env.PYTHON, 'python3', 'python', 'py'].filter(Boolean)) {
    const r = spawnSync(py, ['-c', 'import sys; print(sys.version_info >= (3,10))'], { encoding: 'utf8' });
    if (r.status === 0 && r.stdout.trim() === 'True') return py;
  }
  return null;
}

function doctor(home) {
  const py = findPython();
  if (!py) { console.log('✗ Không thấy Python ≥ 3.10 — engine uid cần Python. Skill vẫn đọc được file tĩnh.'); return 1; }
  const r = spawnSync(py, ['-m', 'ui_intel', 'stats'], {
    encoding: 'utf8', env: { ...process.env, UID_HOME: home, PYTHONPATH: path.join(home, 'engine') },
  });
  if (r.status !== 0) {
    console.log(`✗ Engine lỗi:\n${r.stderr}\nThử: ${py} -m pip install PyYAML jsonschema Jinja2`);
    return 1;
  }
  console.log(`✓ Python: ${py}\n✓ UID_HOME: ${home}\n${r.stdout.split('\n').slice(0, 3).join('\n')}`);
  return 0;
}

function copyAny(src, dest) {
  const st = fs.statSync(src);
  if (st.isDirectory()) {
    fs.mkdirSync(dest, { recursive: true });
    for (const e of fs.readdirSync(src)) {
      if (e === 'node_modules' || e === '__pycache__' || e.endsWith('.egg-info')) continue;
      copyAny(path.join(src, e), path.join(dest, e));
    }
  } else fs.copyFileSync(src, dest);
}

// Package chạy từ cache npx (hoặc --global) → chép dữ liệu ra thư mục cố định.
function materializeHome(home) {
  if (path.resolve(home) === PKG) return home;
  fs.rmSync(home, { recursive: true, force: true });
  fs.mkdirSync(home, { recursive: true });
  for (const item of HOME_ITEMS) {
    const s = path.join(PKG, item);
    if (fs.existsSync(s)) copyAny(s, path.join(home, item));
  }
  console.log(`✓ dữ liệu ${VERSION} → ${home}`);
  return home;
}

function init() {
  const global = process.argv.includes('--global');
  const dir = path.resolve(arg('dir', global ? os.homedir() : '.'));
  const fromCache = /[\\/]_npx[\\/]|[\\/]npm-cache[\\/]/.test(PKG);
  const home = arg('home') ? path.resolve(arg('home')) : (global || fromCache ? materializeHome(STABLE_HOME) : PKG);
  const force = process.argv.includes('--force') || global;
  let targets = arg('target', global ? 'claude,agents' : 'claude').split(',');
  if (targets.includes('all')) targets = [...Object.keys(TARGETS), ...Object.keys(RULE_FILES)];
  const skillSrc = path.join(PKG, 'skill');
  for (const t of targets) {
    if (TARGETS[t]) {
      const rel = TARGETS[t];
      const dest = path.join(dir, rel);
      if (fs.existsSync(dest) && !force) { console.log(`bỏ qua ${rel} (đã có, dùng --force)`); continue; }
      copyDir(skillSrc, dest, { 'skill/scripts/uid': `${rel}/scripts/uid`, 'S=skill/': `S=${rel}/` });
      fs.writeFileSync(path.join(dest, 'scripts', '.uid-home'), home);
      console.log(`✓ ${rel}`);
    } else if (RULE_FILES[t]) {
      const rel = RULE_FILES[t];
      const src = path.join(PKG, rel);
      const dest = path.join(dir, rel);
      if (!fs.existsSync(src)) { console.log(`✗ thiếu ${rel} trong package`); continue; }
      if (fs.existsSync(dest) && !force) { console.log(`bỏ qua ${rel} (đã có, dùng --force)`); continue; }
      fs.mkdirSync(path.dirname(dest), { recursive: true });
      // rule files trỏ skill/scripts/uid → đổi sang đường dẫn tuyệt đối tới package
      const wrapper = path.join(home, 'skill', 'scripts', 'uid').split(path.sep).join('/');
      fs.writeFileSync(dest, fs.readFileSync(src, 'utf8').split('skill/scripts/uid').join(wrapper).split('`skill/').join('`' + home.split(path.sep).join('/') + '/skill/'));
      console.log(`✓ ${rel}`);
    } else console.log(`✗ target không hợp lệ: ${t}`);
  }
  console.log(global ? '\nXong. Mở Claude Code ở bất kỳ dự án nào và nhờ "thiết kế UI…" — skill tự kích hoạt.' : '\nXong. Mở dự án bằng Claude Code (hoặc agent tương ứng) — skill tự kích hoạt.');
  doctor(home);
  return 0;
}

const cmd = process.argv[2];
if (!cmd || cmd === '--help' || cmd === '-h') { help(); process.exit(0); }
if (cmd === '--version' || cmd === '-v') { console.log(VERSION); process.exit(0); }
if (cmd === 'init') process.exit(init());
if (cmd === 'doctor') process.exit(doctor(path.resolve(arg('home', PKG))));
help(); process.exit(2);
