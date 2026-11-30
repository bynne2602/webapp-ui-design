// Tách component từ trang đã render. Trả về {components:[...], responsive:{...}, theme:{...}}.
// Chỉ lưu CẤU TRÚC và SỐ ĐO (kích thước, màu, bo góc, bố cục, số phần tử), không lưu nội dung chữ dài.
// Nhãn ngắn (≤ 40 ký tự) của nút/link được giữ để học cách viết nhãn; không lưu đoạn văn.
(opts) => {
  const MAXN = opts.maxPerType || 12;
  const W = innerWidth, H = innerHeight, docH = Math.max(document.documentElement.scrollHeight, 1);
  const cs = e => getComputedStyle(e);
  const vis = e => { if (!e || !e.getBoundingClientRect) return false; const s = cs(e);
    if (s.visibility === 'hidden' || s.display === 'none' || +s.opacity < 0.05) return false;
    const r = e.getBoundingClientRect(); return r.width > 2 && r.height > 2; };
  const parse = c => { const m = c && c.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number);
    return {r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1}; };
  const hex = o => !o ? null : '#' + [o.r, o.g, o.b].map(v => Math.round(v).toString(16).padStart(2, '0')).join('');
  const bgOf = e => { for (let n = e; n && n.nodeType === 1; n = n.parentElement) { const c = parse(cs(n).backgroundColor); if (c && c.a > 0.5) return hex(c); } return '#ffffff'; };
  const box = e => { const r = e.getBoundingClientRect(); return {x: Math.round(r.left + scrollX), y: Math.round(r.top + scrollY), w: Math.round(r.width), h: Math.round(r.height)}; };
  const short = t => { t = (t || '').replace(/\s+/g, ' ').trim(); return t.length <= 40 ? t : ''; };
  const words = t => ((t || '').trim().match(/\S+/g) || []).length;
  const px = v => Math.round(parseFloat(v) || 0);
  const style = e => { const s = cs(e); const bg = parse(s.backgroundColor);
    return {bg: bg && bg.a > 0.5 ? hex(bg) : null, bg_alpha: bg ? +bg.a.toFixed(2) : 0, under: bgOf(e.parentElement || e), color: hex(parse(s.color)),
      radius: px(s.borderTopLeftRadius), border_w: px(s.borderTopWidth), border_c: px(s.borderTopWidth) ? hex(parse(s.borderTopColor)) : null,
      shadow: s.boxShadow !== 'none', gradient: /gradient/.test(s.backgroundImage), bg_image: /url\(/.test(s.backgroundImage),
      blur: (s.backdropFilter && s.backdropFilter !== 'none') || (s.webkitBackdropFilter && s.webkitBackdropFilter !== 'none') || false,
      font: s.fontFamily.split(',')[0].replace(/["']/g, '').trim(), size: px(s.fontSize), weight: +s.fontWeight || 400,
      upper: s.textTransform === 'uppercase', tracking: s.letterSpacing === 'normal' ? 0 : +(parseFloat(s.letterSpacing) || 0).toFixed(2),
      pad: [px(s.paddingTop), px(s.paddingRight), px(s.paddingBottom), px(s.paddingLeft)], display: s.display, position: s.position, gap: px(s.gap) }; };
  const out = [], errors = [];
  let nav = null, navInfo = null, h1 = null;
  const seen = new Set();
  let uid = 0;
  const push = (type, e, feat) => {
    if (!e || seen.has(e)) return false;
    const n = out.filter(c => c.type === type).length; if (n >= MAXN) return false;
    seen.add(e); const id = `${type}-${++uid}`; e.setAttribute('data-uidc', id);
    out.push({id, type, box: box(e), style: style(e), ...feat}); return true; };
  const visibleIn = (root, sel) => [...root.querySelectorAll(sel)].filter(vis);
  const isPriceText = t => /(\$|€|£|¥|₫)\s?\d|\d[\d.,]*\s?(₫|đ|vnđ|vnd|k\b|tr\b|usd|eur)|\/\s?(mo|month|yr|year|tháng|năm)\b|(free|miễn phí)\b/i.test(t);

  // ---------- announcement bar ----------
  try {
  for (const e of [...document.body.querySelectorAll('body > *, header > *, body > div > *')].filter(vis)) {
    const r = e.getBoundingClientRect();
    if (r.top + scrollY < 2 && r.height >= 24 && r.height <= 64 && r.width > W * 0.9 && words(e.innerText) <= 30 && !e.querySelector('nav, input')) {
      push('announcement', e, {links: visibleIn(e, 'a').length, dismiss: !!e.querySelector('button[aria-label*=close i], button[aria-label*="đóng" i], [class*=close i]'), label: short(e.innerText)}); break; }
  }
  } catch (err) { errors.push('announcement bar' + ": " + err.message); }
  // ---------- navbar ----------
  try {
  const navCands = [...document.querySelectorAll('header, [role=banner], body nav, [class*=navbar i], [class*=header i]')].filter(vis)
    .filter(e => { const r = e.getBoundingClientRect(); return r.top + scrollY < 200 && r.width > W * 0.6 && r.height >= 32 && r.height < Math.max(260, H * 0.4); })
    .sort((a, b) => b.getBoundingClientRect().width * 1000 - a.getBoundingClientRect().width * 1000 + a.getBoundingClientRect().height - b.getBoundingClientRect().height);
  nav = navCands[0];
  if (nav) {
    const links = visibleIn(nav, 'a, button').filter(a => a.getBoundingClientRect().height < 80);
    const ham = links.find(b => b.matches('[aria-expanded], [aria-controls], [class*=burger i], [class*=menu-toggle i], [class*=hamburger i], [aria-label*=menu i]') && b.getBoundingClientRect().width < 70);
    const logo = nav.querySelector('a[href="/"], a[href="./"], [class*=logo i], img, svg');
    const lr = logo && vis(logo) ? logo.getBoundingClientRect() : null;
    const btns = links.filter(b => { const s = style(b); return (s.bg && s.bg !== s.under) || s.border_w > 0; });
    const pos = cs(nav).position;
    navInfo = {links: links.length, text_links: links.filter(a => words(a.innerText) > 0 && words(a.innerText) <= 4).length, hamburger: !!ham, cta_buttons: btns.length,
      logo_pos: lr ? (Math.abs(lr.left + lr.width / 2 - W / 2) < W * 0.1 ? 'center' : (lr.left < W / 2 ? 'left' : 'right')) : 'none',
      search: !!nav.querySelector('input[type=search], [role=search], input[name*=q], input[placeholder]'), sticky: pos === 'fixed' || pos === 'sticky',
      transparent_over_media: !style(nav).bg && !!document.elementsFromPoint(W / 2, nav.getBoundingClientRect().bottom + 20).find(x => x.matches && x.matches('img, video, picture, canvas')),
      rows: new Set(links.map(a => Math.round(a.getBoundingClientRect().top / 20))).size, cta_labels: btns.map(b => short(b.innerText)).filter(Boolean).slice(0, 3)};
    push('navbar', nav, navInfo);
  }
  } catch (err) { errors.push('navbar' + ": " + err.message); }
  // ---------- hero ----------
  try {
  h1 = [...document.querySelectorAll('h1, [class*=hero i] h2, main h2')].filter(vis).find(e => e.getBoundingClientRect().top + scrollY < H * 1.2);
  if (h1) {
    let sec = h1;
    for (let n = h1.parentElement; n && n !== document.body; n = n.parentElement) { const r = n.getBoundingClientRect(); if (r.width >= W * 0.8 && r.height >= Math.min(320, H * 0.4)) { sec = n; break; } }
    const r = sec.getBoundingClientRect(), hr = h1.getBoundingClientRect();
    const media = visibleIn(sec, 'img, video, picture, canvas, svg').filter(m => { const b = m.getBoundingClientRect(); return b.width * b.height > 40000; });
    const ctas = visibleIn(sec, 'a, button').filter(b => { const s = style(b); const bb = b.getBoundingClientRect(); return bb.height >= 32 && bb.height <= 80 && ((s.bg && s.bg !== s.under) || s.border_w > 0); });
    const mediaSide = media.length ? (() => { const m = media[0].getBoundingClientRect(); if (m.width > r.width * 0.8) return 'background'; return m.left > hr.left + hr.width * 0.5 ? 'right' : (m.top > hr.bottom ? 'below' : 'left'); })() : 'none';
    const hs = cs(h1);
    push('hero', sec, {h1_size: px(hs.fontSize), h1_weight: +hs.fontWeight, h1_lines: Math.max(1, Math.round(hr.height / (parseFloat(hs.lineHeight) || px(hs.fontSize) * 1.2))),
      h1_words: words(h1.innerText), align: Math.abs(hr.left + hr.width / 2 - (r.left + r.width / 2)) < r.width * 0.08 && hs.textAlign !== 'left' ? 'center' : 'left',
      media: mediaSide, video: !!sec.querySelector('video'), ctas: ctas.length, cta_labels: ctas.map(b => short(b.innerText)).filter(Boolean).slice(0, 3),
      input: !!sec.querySelector('input:not([type=hidden])'), height_vh: +(r.height / H).toFixed(2), eyebrow: !!(h1.previousElementSibling && vis(h1.previousElementSibling) && words(h1.previousElementSibling.innerText) <= 8),
      proof: /\b(\d[\d.,]*\s?(k|m|\+|%)|★|stars?|reviews?|đánh giá|khách hàng)\b/i.test(sec.innerText || '')});
  }
  } catch (err) { errors.push('hero' + ": " + err.message); }
  // ---------- buttons ----------
  try {
  const sig = new Set();
  for (const b of [...document.querySelectorAll('button, a, [role=button], input[type=submit], input[type=button]')].filter(vis)) {
    const r = b.getBoundingClientRect(); if (r.height < 24 || r.height > 80 || r.width < 32 || r.width > 520) continue;
    const s = style(b); const filled = s.bg && s.bg !== s.under; const outlined = s.border_w > 0 && !filled;
    if (!filled && !outlined) continue;
    const label = short(b.innerText || b.value); if (!label && !b.querySelector('svg, img')) continue;
    const shape = s.radius >= r.height / 2 - 1 ? 'pill' : s.radius >= 10 ? 'rounded' : s.radius >= 3 ? 'soft' : 'square';
    const k = [shape, filled ? s.bg : 'o' + s.border_c, Math.round(r.height / 4)].join('|'); if (sig.has(k)) continue; sig.add(k);
    push('button', b, {fill: filled ? 'solid' : 'outline', shape, height: Math.round(r.height), width: Math.round(r.width), label, icon: !!b.querySelector('svg, img, i'),
      icon_only: !label, in_nav: !!(nav && nav.contains(b)), in_hero: !!(h1 && out.find(c => c.type === 'hero') && document.querySelector('[data-uidc^=hero]') && document.querySelector('[data-uidc^=hero]').contains(b))});
  }
  } catch (err) { errors.push('buttons' + ": " + err.message); }
  // ---------- forms ----------
  try {
  const formRoots = new Set([...document.querySelectorAll('form')].filter(vis));
  for (const i of [...document.querySelectorAll('input:not([type=hidden]):not([type=checkbox]):not([type=radio]), textarea, select')].filter(vis)) {
    if (i.closest('form')) continue; let p = i.parentElement;
    for (let k = 0; k < 4 && p; k++, p = p.parentElement) if (visibleIn(p, 'button, input[type=submit], a[class*=btn i]').length) { formRoots.add(p); break; }
  }
  for (const f of formRoots) {
    const fields = visibleIn(f, 'input:not([type=hidden]):not([type=submit]):not([type=button]), textarea, select'); if (!fields.length) continue;
    const types = fields.map(x => (x.type || x.tagName).toLowerCase());
    const labels = fields.filter(x => { if (x.id && document.querySelector(`label[for="${CSS.escape(x.id)}"]`)) return vis(document.querySelector(`label[for="${CSS.escape(x.id)}"]`)); const l = x.closest('label'); return l && vis(l) && words(l.innerText) > 0; }).length;
    const tops = new Set(fields.map(x => Math.round(x.getBoundingClientRect().top / 12))).size;
    const names = fields.map(x => (x.name + ' ' + x.placeholder + ' ' + (x.getAttribute('aria-label') || '') + ' ' + x.type).toLowerCase()).join(' ');
    const kind = /search|tìm|q\b/.test(names) && fields.length <= 3 ? 'search' : /password|mật khẩu/.test(names) ? (fields.length >= 3 ? 'signup' : 'login')
      : /card|cvc|expiry|zip|postal|address|địa chỉ/.test(names) ? 'checkout' : fields.length === 1 && /email/.test(names) ? 'newsletter'
      : /message|tin nhắn|nội dung|textarea/.test(names + types.join(' ')) ? 'contact' : 'other';
    const fi = fields[0], fs = style(fi), fr = fi.getBoundingClientRect();
    const sub = visibleIn(f, 'button, input[type=submit]')[0];
    push('form', f, {kind, fields: fields.length, types: [...new Set(types)].slice(0, 6), visible_labels: labels, placeholder_only: fields.filter(x => x.placeholder).length - labels > 0,
      layout: tops <= 1 && fields.length >= 1 && sub && Math.abs(sub.getBoundingClientRect().top - fr.top) < 20 ? 'inline' : 'stacked',
      input_h: Math.round(fr.height), input_radius: fs.radius, input_border: fs.border_w, input_bg: fs.bg, submit_label: sub ? short(sub.innerText || sub.value) : '',
      required_marks: /\*/.test(f.innerText || ''), help_text: visibleIn(f, '[class*=help i], [class*=hint i], small, [id*=desc i]').length});
    for (const x of fields.slice(0, 2)) push('input', x, {kind: (x.type || x.tagName).toLowerCase(), height: Math.round(x.getBoundingClientRect().height), has_label: labels > 0, placeholder: !!x.placeholder, icon: !!(x.parentElement && x.parentElement.querySelector('svg'))});
  }
  } catch (err) { errors.push('forms' + ": " + err.message); }
  // ---------- pricing ----------
  try {
  const priceEls = [...document.querySelectorAll('body *')].filter(e => e.children.length <= 3 && vis(e) && isPriceText(e.textContent || '') && (e.textContent || '').length < 60 && px(cs(e).fontSize) >= 18);
  const groups = new Map();
  for (const p of priceEls) { let c = p; for (let k = 0; k < 7 && c.parentElement; k++) { c = c.parentElement; const sibs = [...c.children].filter(vis); if (sibs.length >= 2 && sibs.length <= 6) {
        const withPrice = sibs.filter(s => priceEls.some(pe => s.contains(pe))); if (withPrice.length >= 2) { groups.set(c, withPrice); break; } } } }
  for (const [g, tiers] of groups) {
    const rs = tiers.map(t => t.getBoundingClientRect()); if (rs.some(r => r.height < 120)) continue;
    const st = tiers.map(style); const bgs = st.map(s => s.bg || s.under);
    const odd = bgs.findIndex(b => bgs.filter(x => x === b).length === 1 && tiers.length >= 3);
    const scaled = rs.findIndex(r => r.height > Math.max(...rs.filter((_, i) => i !== rs.indexOf(r)).map(x => x.height)) * 1.06);
    const root = g.parentElement || g;
    push('pricing', g, {tiers: tiers.length, highlighted: odd >= 0 || scaled >= 0 || tiers.some(t => /popular|recommended|best|phổ biến|khuyên dùng/i.test(t.innerText || '')),
      toggle: !!root.querySelector('[role=switch], [role=tablist], input[type=checkbox]') || /(monthly|annual|yearly|theo tháng|theo năm)/i.test(root.innerText || ''),
      feature_items: Math.round(tiers.map(t => visibleIn(t, 'li').length).reduce((a, b) => a + b, 0) / tiers.length),
      cta_per_tier: tiers.every(t => visibleIn(t, 'a, button').length > 0), currency: ((g.innerText || '').match(/\$|€|£|₫|đ|vnđ|vnd/i) || [''])[0].toLowerCase(),
      columns: new Set(rs.map(r => Math.round(r.top / 40))).size === 1 ? tiers.length : 'stacked', radius: st[0].radius, border: st[0].border_w > 0, shadow: st[0].shadow});
  }
  } catch (err) { errors.push('pricing' + ": " + err.message); }
  // ---------- card grids + feature grids + logo strips ----------
  try {
  for (const c of [...document.querySelectorAll('ul, ol, div, section')].filter(vis)) {
    const kids = [...c.children].filter(vis); if (kids.length < 3 || kids.length > 24) continue;
    const rs = kids.map(k => k.getBoundingClientRect()); const w0 = rs[0].width, h0 = rs[0].height;
    if (!rs.every(r => Math.abs(r.width - w0) < w0 * 0.15 && Math.abs(r.height - h0) < h0 * 0.35)) continue;
    const rows = new Set(rs.map(r => Math.round(r.top / 20))).size; const cols = Math.round(kids.length / rows);
    const imgs = kids.filter(k => k.querySelector('img, picture, video')).length, heads = kids.filter(k => k.querySelector('h2, h3, h4, strong, [class*=title i]')).length;
    const svgs = kids.filter(k => k.querySelector('svg')).length, txt = kids.map(k => words(k.innerText));
    if (w0 < 60 || h0 < 24) continue;
    if (imgs >= kids.length * 0.8 && txt.every(t => t <= 2) && h0 < 120 && rows <= 2) { push('logo_strip', c, {items: kids.length, rows, grayscale: kids.some(k => /grayscale/.test(cs(k.querySelector('img') || k).filter))}); continue; }
    if (heads >= kids.length * 0.7 && h0 >= 80) {
      const s0 = style(kids[0]);
      if (imgs >= kids.length * 0.7) push('card', c, {items: kids.length, columns: cols, rows, image: true, radius: s0.radius, border: s0.border_w > 0, shadow: s0.shadow, bg: s0.bg, words: Math.round(txt.reduce((a, b) => a + b, 0) / kids.length), price: kids.some(k => isPriceText(k.innerText || ''))});
      else if (svgs >= kids.length * 0.6 || txt.every(t => t < 60)) push('feature_grid', c, {items: kids.length, columns: cols, rows, icon: svgs >= kids.length * 0.6, radius: s0.radius, border: s0.border_w > 0, bg: s0.bg, words: Math.round(txt.reduce((a, b) => a + b, 0) / kids.length)});
    }
  }
  } catch (err) { errors.push('card grids + feature grids + logo strips' + ": " + err.message); }
  // ---------- footer ----------
  try {
  const foot = [...document.querySelectorAll('footer, [role=contentinfo]')].filter(vis).sort((a, b) => b.getBoundingClientRect().height - a.getBoundingClientRect().height)[0];
  if (foot) { const cols = [...foot.querySelectorAll('ul, nav, div')].filter(d => vis(d) && visibleIn(d, ':scope > li > a, :scope > a').length >= 3);
    push('footer', foot, {links: visibleIn(foot, 'a').length, columns: Math.min(12, new Set(cols.map(d => Math.round(d.getBoundingClientRect().left / 40))).size),
      newsletter: !!foot.querySelector('input[type=email], input[name*=mail i]'), social: visibleIn(foot, 'a[href*="facebook"], a[href*="instagram"], a[href*="linkedin"], a[href*="x.com"], a[href*="twitter"], a[href*="youtube"], a[href*="tiktok"], a[href*="zalo"]').length,
      dark: (() => { const c = parse(cs(foot).backgroundColor) || parse(bgOf(foot)); return false; })() || (() => { const h = bgOf(foot); const v = parseInt(h.slice(1), 16); const r = v >> 16, g = (v >> 8) & 255, b = v & 255; return (0.2126 * r + 0.7152 * g + 0.0722 * b) < 90; })(),
      legal: /(privacy|terms|cookie|bảo mật|điều khoản|giấy phép|mst|đkkd)/i.test(foot.innerText || ''), locale_switch: !!foot.querySelector('select, [aria-label*=language i], [aria-label*="ngôn ngữ" i]'),
      height: Math.round(foot.getBoundingClientRect().height)}); }
  } catch (err) { errors.push('footer' + ": " + err.message); }
  // ---------- nhỏ: tabs, accordion, breadcrumb, pagination, badge, testimonial, stats, modal/cookie, cta band, table, carousel, sidebar, bottom tab bar ----------
  try {
  for (const t of visibleIn(document, '[role=tablist]')) push('tabs', t, {tabs: visibleIn(t, '[role=tab]').length, style: style(t).bg ? 'segmented' : 'underline'});
  const accs = new Set(); for (const d of visibleIn(document, 'details, button[aria-expanded]')) { const p = d.parentElement; if (p && [...p.children].filter(x => x.matches('details, button[aria-expanded], div, li') && vis(x)).length >= 3 && !(nav && nav.contains(d))) accs.add(p.closest('section, ul, div') || p); }
  for (const a of accs) push('accordion', a, {items: visibleIn(a, 'details, button[aria-expanded]').length, native: !!a.querySelector('details')});
  for (const b of visibleIn(document, 'nav[aria-label*=breadcrumb i], [class*=breadcrumb i], ol[itemtype*=BreadcrumbList]')) push('breadcrumb', b, {items: visibleIn(b, 'a, li').length});
  for (const p of visibleIn(document, 'nav[aria-label*=pagination i], [class*=pagination i]')) push('pagination', p, {items: visibleIn(p, 'a, button').length});
  for (const t of visibleIn(document, 'blockquote, [class*=testimonial i], [class*=review i]').filter(t => t.getBoundingClientRect().height > 60 && words(t.innerText) > 6)) push('testimonial', t, {avatar: !!t.querySelector('img'), stars: /★|star|sao/i.test(t.innerHTML.slice(0, 4000)), words: words(t.innerText)});
  for (const m of visibleIn(document, 'dialog[open], [role=dialog], [aria-modal=true], [class*=cookie i], [id*=cookie i], [class*=consent i]')) {
    const s = cs(m); if (!(s.position === 'fixed' || s.position === 'absolute' || m.tagName === 'DIALOG')) continue;
    const isCookie = /cookie|consent|gdpr|chấp nhận/i.test(m.innerText || '');
    push(isCookie ? 'cookie' : 'modal', m, {buttons: visibleIn(m, 'button, a[role=button]').length, reject: /reject|decline|từ chối|only necessary|necessary only/i.test(m.innerText || ''),
      covers: +(m.getBoundingClientRect().width * m.getBoundingClientRect().height / (W * H)).toFixed(2), position: m.getBoundingClientRect().top > H * 0.5 ? 'bottom' : (m.getBoundingClientRect().top < 10 ? 'top' : 'center')});
  }
  for (const b of [...document.querySelectorAll('span, a, div, li')].filter(e => { if (!vis(e) || e.children.length > 1) return false; const r = e.getBoundingClientRect(); const s = style(e);
      return r.height >= 16 && r.height <= 34 && r.width < 220 && s.radius >= 4 && s.bg && s.bg !== s.under && words(e.innerText) >= 1 && words(e.innerText) <= 4; })) {
    push('badge', b, {shape: style(b).radius >= b.getBoundingClientRect().height / 2 - 1 ? 'pill' : 'rounded', label: short(b.innerText), upper: style(b).upper});
  }
  const statEls = [...document.querySelectorAll('body *')].filter(e => e.children.length === 0 && vis(e) && px(cs(e).fontSize) >= 28 && /^[\s\d.,+%×xkKmMbB$₫đ<>~]+$/.test(e.textContent || '') && /\d/.test(e.textContent || ''));
  const statGroups = new Set(statEls.map(e => { let c = e; for (let k = 0; k < 4 && c.parentElement; k++) c = c.parentElement; return c; }));
  for (const g of statGroups) push('stats', g, {items: statEls.filter(e => g.contains(e)).length});
  for (const sec of visibleIn(document, 'section, [class*=cta i]').filter(s => { const r = s.getBoundingClientRect(); return r.top + scrollY > docH * 0.5 && r.width > W * 0.6 && r.height > 120 && r.height < 600; })) {
    const hs = visibleIn(sec, 'h2, h3'), bs = visibleIn(sec, 'a, button').filter(b => { const s = style(b); return (s.bg && s.bg !== s.under) || s.border_w > 0; });
    if (hs.length === 1 && bs.length >= 1 && bs.length <= 3 && words(sec.innerText) < 60) push('cta_band', sec, {buttons: bs.length, tinted: style(sec).bg && style(sec).bg !== bgOf(sec.parentElement || document.body), input: !!sec.querySelector('input')});
  }
  for (const t of visibleIn(document, 'table').filter(t => t.rows.length >= 3)) push('table', t, {rows: t.rows.length, cols: t.rows[0] ? t.rows[0].cells.length : 0, sticky_head: !!t.querySelector('thead th') && ['sticky'].includes(cs(t.querySelector('thead th')).position), zebra: (() => { const r = t.tBodies[0] && t.tBodies[0].rows; return r && r.length > 2 ? style(r[0]).bg !== style(r[1]).bg : false; })()});
  for (const c of visibleIn(document, '[aria-roledescription=carousel], .swiper, .splide, .slick-slider, [class*=carousel i]').filter(c => c.getBoundingClientRect().width > W * 0.4)) push('carousel', c, {arrows: visibleIn(c, 'button, [class*=arrow i], [class*=prev i], [class*=next i]').length > 0, dots: visibleIn(c, '[class*=dot i], [class*=bullet i], [role=tab]').length, pause: !!c.querySelector('[aria-label*=pause i], [aria-label*=dừng i]'), autoplay_hint: /autoplay/i.test(c.outerHTML.slice(0, 3000))});
  for (const s of visibleIn(document, 'aside, nav').filter(s => { const r = s.getBoundingClientRect(); return r.left < 10 && r.width < 340 && r.width > 48 && r.height > H * 0.6; })) push('sidebar', s, {width: Math.round(s.getBoundingClientRect().width), items: visibleIn(s, 'a, button').length, icons: visibleIn(s, 'svg').length});
  for (const b of [...document.querySelectorAll('nav, div, footer')].filter(e => { if (!vis(e)) return false; const s = cs(e), r = e.getBoundingClientRect(); return (s.position === 'fixed' || s.position === 'sticky') && r.bottom >= H - 2 && r.height < 100 && r.width > W * 0.9; }))
    push('bottom_bar', b, {items: visibleIn(b, 'a, button').length, icons: visibleIn(b, 'svg, img').length, labels: visibleIn(b, 'a, button').filter(x => words(x.innerText) > 0).length});
  for (const s of visibleIn(document, 'input[type=search], [role=search], input[placeholder*=search i], input[placeholder*=tìm i]').slice(0, 2)) push('search', s.closest('form, [role=search]') || s, {suggest: !!document.querySelector('[role=listbox], [role=combobox]'), icon: !!((s.parentElement || s).querySelector('svg')), height: Math.round(s.getBoundingClientRect().height)});

  } catch (err) { errors.push('nhỏ: tabs, accordion, breadcrumb, pagination, badge, testimonial, stats, modal/cookie, cta band, table, carousel, sidebar, bottom tab bar' + ": " + err.message); }
  // ---------- responsive + theme ----------
  const grids = [...document.querySelectorAll('main *, body > div *')].slice(0, 4000).filter(e => { const d = cs(e).display; return (d.includes('grid') || d.includes('flex')) && vis(e) && e.children.length >= 3 && e.getBoundingClientRect().width > W * 0.6; });
  const colsOf = e => { const kids = [...e.children].filter(vis); if (!kids.length) return 0; const t0 = Math.round(kids[0].getBoundingClientRect().top); return kids.filter(k => Math.abs(k.getBoundingClientRect().top - t0) < 4).length; };
  const colHist = {}; for (const g of grids.slice(0, 200)) { const c = Math.min(colsOf(g), 8); colHist[c] = (colHist[c] || 0) + 1; }
  const texts = [...document.querySelectorAll('p')].filter(vis).slice(0, 80);
  const body = texts.length ? texts.map(p => px(cs(p).fontSize)).sort((a, b) => a - b)[Math.floor(texts.length / 2)] : 0;
  const lineLen = texts.length ? Math.round(texts.map(p => p.getBoundingClientRect().width / ((parseFloat(cs(p).fontSize) || 16) * 0.5)).sort((a, b) => a - b)[Math.floor(texts.length / 2)]) : 0;
  const container = Math.max(0, ...[...document.querySelectorAll('main > *, body > div > *, section > div')].filter(vis).slice(0, 300).map(e => { const s = cs(e); return s.maxWidth && s.maxWidth !== 'none' ? px(s.maxWidth) : 0; }).filter(v => v && v <= 2000));
  const targets = [...document.querySelectorAll('a, button, input, select, [role=button]')].filter(vis).slice(0, 400).map(e => e.getBoundingClientRect()).filter(r => r.top < H * 3);
  const small = targets.filter(r => r.width < 24 || r.height < 24).length;
  const h1s = h1 ? px(cs(h1).fontSize) : 0;
  const responsive = {viewport: W, overflow_x: document.documentElement.scrollWidth > W + 2, body_size: body, h1_size: h1s, median_line_chars: lineLen, container_max: container,
    grid_columns: colHist, nav_hamburger: navInfo ? navInfo.hamburger : null, nav_links_visible: navInfo ? navInfo.text_links : 0,
    targets: targets.length, targets_under_24: small, fluid_type: [...document.styleSheets].some(sh => { try { return [...sh.cssRules].some(r => /clamp\(|\d+(\.\d+)?vw/.test(r.cssText || '')); } catch (_) { return false; } }),
    container_queries: [...document.styleSheets].some(sh => { try { return [...sh.cssRules].some(r => r.type === 12 || /@container/.test(r.cssText || '')); } catch (_) { return false; } })};
  const root = document.documentElement;
  const toggle = !!document.querySelector('[aria-label*=theme i], [aria-label*="dark mode" i], [aria-label*="chế độ tối" i], [class*=theme-toggle i], [data-theme-toggle], button[title*=theme i]');
  const theme = {bg: bgOf(document.body), text: hex(parse(cs(document.body).color)), color_scheme: cs(root).colorScheme || '', data_theme: root.getAttribute('data-theme') || root.getAttribute('data-color-mode') || (root.className.match(/\b(dark|light)\b/) || [''])[0], toggle,
    meta_color_scheme: (document.querySelector('meta[name=color-scheme]') || {}).content || '', meta_theme_color: [...document.querySelectorAll('meta[name=theme-color]')].map(m => (m.media || '') + ' ' + m.content).slice(0, 2)};
  return {components: out, responsive, theme, errors, counts: out.reduce((m, c) => (m[c.type] = (m[c.type] || 0) + 1, m), {})};
}
