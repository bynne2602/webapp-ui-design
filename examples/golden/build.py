"""Golden screens: 8 trang theo ngành × hướng thiết kế, dựng bằng kit + token. Nội dung giả định cho ví dụ.
Mỗi trang áp dụng kỹ thuật cấu trúc ghi trong docs/research/industries.md (học cấu trúc, không chép thương hiệu)."""
from pathlib import Path
H = Path(__file__).resolve().parent
ROOT = H.parents[1]
SPRITE = (ROOT / "skill/kit/icons.svg").read_text(encoding="utf-8")
def ic(n, cls="ui-icon"): return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{n}"/></svg>'
def ics(n): return ic(n, "ui-icon ui-icon--sm")

BASE_CSS = """
body { margin: 0; }
.wrap { width: min(100% - 2 * var(--space-gutter), var(--size-container-xl)); margin-inline: auto; }
.sec { padding-block: clamp(var(--space-12), 8vw, var(--space-24)); }
.sec--tint { background: var(--color-bg-subtle); }
.eyebrow { font-size: var(--font-size-xs); letter-spacing: var(--font-tracking-label); text-transform: uppercase; color: var(--color-text-muted); font-weight: var(--font-weight-semibold); margin: 0 0 var(--space-3); }
h1, h2, h3 { font-family: var(--font-family-display); line-height: var(--font-line-height-tight); margin: 0; letter-spacing: var(--font-tracking-tight); }
h1 { font-size: clamp(var(--font-size-4xl), 5.5vw, var(--font-size-6xl)); }
h2 { font-size: clamp(var(--font-size-2xl), 3.2vw, var(--font-size-4xl)); }
h3 { font-size: var(--font-size-lg); line-height: var(--font-line-height-snug); }
p { margin: 0; }
.muted { color: var(--color-text-muted); }
.lead { font-size: var(--font-size-lg); color: var(--color-text-muted); max-width: 60ch; }
.stack > * + * { margin-top: var(--space-4); }
.row { display: flex; flex-wrap: wrap; gap: var(--space-3); align-items: center; }
.num { font-variant-numeric: tabular-nums; }
td.num, b.num, output.num, strong.num, dd.num, span.num:not(.hint) { white-space: nowrap; }
.ui-footer h3 { font-family: var(--font-family-sans); letter-spacing: normal; font-weight: var(--font-weight-semibold); }
.art { display: block; width: 100%; height: 100%; }
.field { display: grid; gap: var(--space-1); font-size: var(--font-size-sm); font-weight: var(--font-weight-medium); }
.field input, .field select, .field textarea { font: inherit; font-weight: var(--font-weight-regular); min-height: var(--input-height); padding: var(--space-2) var(--space-3); border-radius: var(--input-radius);
  border: var(--border-width-thin) solid var(--input-border); background: var(--input-bg); color: var(--color-text-default); width: 100%; }
.field textarea { min-height: 120px; resize: vertical; }
.hint { font-size: var(--font-size-sm); color: var(--color-text-muted); font-weight: var(--font-weight-regular); }
.card { background: var(--card-bg); border: var(--border-width-thin) solid var(--card-border); border-radius: var(--card-radius); padding: var(--card-padding); }
.seg { display: inline-flex; padding: var(--space-1); background: var(--color-surface-sunken); border-radius: var(--radius-md); gap: var(--space-1); }
.seg button { font: inherit; font-size: var(--font-size-sm); min-height: var(--size-control-sm); padding: 0 var(--space-4); border: 0; border-radius: var(--radius-sm); background: none; color: var(--color-text-muted); cursor: pointer; }
.seg button[aria-pressed="true"] { background: var(--color-surface-raised); color: var(--color-text-default); box-shadow: var(--shadow-1); font-weight: var(--font-weight-semibold); }
table { border-collapse: collapse; width: 100%; font-size: var(--font-size-sm); }
th, td { text-align: left; padding: var(--space-3); border-bottom: var(--border-width-thin) solid var(--color-border-subtle); }
th { font-weight: var(--font-weight-semibold); color: var(--color-text-muted); font-size: var(--font-size-xs); letter-spacing: var(--font-tracking-label); text-transform: uppercase; }
.tag { display: inline-block; font-size: var(--font-size-xs); padding: var(--space-1) var(--space-2); border-radius: var(--radius-sm); background: var(--color-status-info-bg); color: var(--color-status-info-text); font-weight: var(--font-weight-semibold); }
.tag--ok { background: var(--color-status-success-bg); color: var(--color-status-success-text); }
.tag--warn { background: var(--color-status-warning-bg); color: var(--color-status-warning-text); }
.tap { display: inline-flex; align-items: center; min-block-size: var(--size-target-min); }
input[type=radio], input[type=checkbox] { inline-size: var(--size-target-min); block-size: var(--size-target-min); margin: 0; accent-color: var(--color-action-primary); }
"""
def page(slug, title, preset, theme, body, css="", note=""):
    th = f' data-theme="{theme}"' if theme else ""
    html = f'''<!doctype html>
<html lang="vi"{th}>
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<!-- Golden screen: {note} Nội dung giả định cho ví dụ. -->
<link rel="stylesheet" href="../../../tokens/exports/{preset}/tokens.css">
<link rel="stylesheet" href="../../../skill/kit/kit.css">
<style>{BASE_CSS}{css}</style></head>
<body class="ui-root">
{SPRITE}
<a class="ui-skip" href="#main">Bỏ qua tới nội dung</a>
{body}
<script src="../../../skill/kit/kit.js"></script><script>UIKit.init()</script>
</body></html>'''
    d = H / slug; d.mkdir(exist_ok=True); (d / "index.html").write_text(html, encoding="utf-8")
    return slug

# ---------- minh hoạ tự vẽ ----------
def bowl(label="Bát phở bò"):
    return f'''<svg class="art" viewBox="0 0 600 600" role="img" aria-label="{label}" preserveAspectRatio="xMidYMid slice">
<rect width="600" height="600" fill="var(--color-surface-sunken)"/><circle cx="300" cy="320" r="220" fill="var(--color-surface-raised)"/>
<circle cx="300" cy="320" r="178" fill="var(--color-data-3)"/><path d="M160 300 C220 260 380 260 440 300" stroke="var(--color-surface-raised)" stroke-width="10" fill="none" stroke-linecap="round"/>
<path d="M170 340 C240 300 360 300 430 340" stroke="var(--color-surface-raised)" stroke-width="10" fill="none" stroke-linecap="round"/>
<circle cx="230" cy="260" r="34" fill="var(--color-data-4)"/><circle cx="370" cy="380" r="28" fill="var(--color-data-4)"/><g fill="var(--color-data-6)"><circle cx="330" cy="250" r="12"/><circle cx="350" cy="270" r="10"/><circle cx="250" cy="390" r="12"/></g>
<rect x="420" y="80" width="12" height="260" rx="6" transform="rotate(25 426 210)" fill="var(--color-text-default)"/><rect x="446" y="86" width="12" height="260" rx="6" transform="rotate(25 452 216)" fill="var(--color-text-default)"/></svg>'''
def facade(label):
    houses = ""
    for k, (w, h) in enumerate([(170, 300), (150, 340), (190, 280), (160, 360), (180, 310), (150, 330), (200, 290)]):
        x = sum(v[0] for v in [(170,0),(150,0),(190,0),(160,0),(180,0),(150,0),(200,0)][:k]) + 10
        y = 500 - h
        tone = ["var(--color-surface-raised)", "var(--color-surface-sunken)"][k % 2]
        houses += (f'<rect x="{x}" y="{y}" width="{w-8}" height="{h}" fill="{tone}" stroke="var(--color-text-default)" stroke-width="2"/>'
                   f'<path d="M{x-6} {y} L{x+(w-8)/2} {y-46} L{x+w-2} {y}Z" fill="var(--color-text-muted)" opacity=".55"/>'
                   f'<rect x="{x+24}" y="{y+40}" width="{w-56}" height="70" fill="var(--color-text-muted)" opacity=".3"/>'
                   f'<rect x="{x+16}" y="{y+120}" width="{w-40}" height="8" fill="var(--color-text-default)"/>'
                   f'<rect x="{x+34}" y="{y+170}" width="{w-76}" height="{h-170}" fill="var(--color-text-default)" opacity=".12"/>')
    return f'''<svg class="art" viewBox="0 0 1220 500" role="img" aria-label="{label}" preserveAspectRatio="xMidYMax slice"><rect width="1220" height="500" fill="var(--color-surface-sunken)"/>{houses}</svg>'''

def room(i=0, label="Phòng"):
    c = "var(--color-text-muted)"; op = [".28", ".4", ".52", ".64"][i % 4]
    return f'''<svg class="art" viewBox="0 0 400 500" role="img" aria-label="{label}" preserveAspectRatio="xMidYMid slice"><rect width="400" height="500" fill="var(--color-surface-sunken)"/>
<rect x="40" y="60" width="150" height="190" fill="{c}" opacity="{op}"/><rect x="40" y="60" width="150" height="190" fill="none" stroke="var(--color-text-default)" stroke-width="3"/><path d="M115 60v190M40 155h150" stroke="var(--color-text-default)" stroke-width="2"/>
<rect x="60" y="320" width="280" height="90" rx="6" fill="var(--color-surface-raised)"/><rect x="60" y="300" width="90" height="40" rx="10" fill="var(--color-surface-default)"/><rect x="60" y="410" width="280" height="14" fill="var(--color-text-default)"/>
<circle cx="300" cy="150" r="34" fill="var(--color-surface-raised)"/><path d="M300 184v100" stroke="var(--color-text-default)" stroke-width="3"/></svg>'''
def car(color="var(--color-data-1)"):
    return f'''<svg class="art" viewBox="0 0 800 420" role="img" aria-label="Xe điện SUV 5 chỗ, nhìn ngang" preserveAspectRatio="xMidYMid meet">
<ellipse cx="400" cy="360" rx="330" ry="18" fill="var(--color-surface-sunken)"/>
<path d="M90 300 C90 250 120 230 170 222 L270 160 C300 140 340 132 400 132 L520 132 C570 132 600 150 630 180 L690 230 C720 238 730 260 730 300 L730 320 L90 320Z" fill="{color}"/>
<path d="M290 170 L340 150 L450 150 L450 222 L250 222Z M470 150 L540 150 C565 150 585 165 605 190 L625 222 L470 222Z" fill="var(--color-surface-raised)" opacity=".85"/>
<circle cx="230" cy="320" r="52" fill="var(--color-text-default)"/><circle cx="230" cy="320" r="26" fill="var(--color-surface-sunken)"/>
<circle cx="600" cy="320" r="52" fill="var(--color-text-default)"/><circle cx="600" cy="320" r="26" fill="var(--color-surface-sunken)"/>
<rect x="690" y="250" width="34" height="12" rx="6" fill="var(--color-surface-raised)"/></svg>'''
def kids():
    return '''<svg class="art" viewBox="0 0 600 460" role="img" aria-label="Minh hoạ: các em nhỏ ăn trưa ở điểm trường vùng cao" preserveAspectRatio="xMidYMid slice"><rect width="600" height="460" fill="var(--color-surface-sunken)"/>
<path d="M0 300 L140 170 L260 280 L380 150 L600 320 V460 H0Z" fill="var(--color-data-2)" opacity=".5"/><rect x="60" y="330" width="480" height="24" rx="6" fill="var(--color-text-default)"/>
<g><circle cx="150" cy="250" r="34" fill="var(--color-data-3)"/><rect x="118" y="284" width="64" height="50" rx="20" fill="var(--color-action-primary)"/></g>
<g><circle cx="300" cy="240" r="36" fill="var(--color-data-3)"/><rect x="266" y="276" width="68" height="58" rx="22" fill="var(--color-action-primary)"/></g>
<g><circle cx="450" cy="252" r="32" fill="var(--color-data-3)"/><rect x="420" y="284" width="60" height="50" rx="20" fill="var(--color-action-primary)"/></g>
<g fill="var(--color-surface-raised)"><ellipse cx="150" cy="328" rx="30" ry="9"/><ellipse cx="300" cy="328" rx="30" ry="9"/><ellipse cx="450" cy="328" rx="30" ry="9"/></g></svg>'''
def map_vn():
    return '''<svg class="art" viewBox="0 0 400 300" role="img" aria-label="Sơ đồ tuyến giao hàng Hà Nội – Đà Nẵng – TP.HCM" preserveAspectRatio="xMidYMid meet"><rect width="400" height="300" rx="12" fill="var(--color-surface-sunken)"/>
<path d="M150 40 C190 70 170 110 210 140 C250 170 230 200 250 250" stroke="var(--color-border-strong)" stroke-width="3" fill="none" stroke-dasharray="6 6"/>
<g fill="var(--color-action-primary)"><circle cx="150" cy="40" r="9"/><circle cx="210" cy="140" r="9"/><circle cx="250" cy="250" r="9"/></g>
<g font-family="inherit" font-size="14" fill="var(--color-text-default)"><text x="166" y="45">Hà Nội</text><text x="226" y="145">Đà Nẵng</text><text x="266" y="255">TP.HCM</text></g></svg>'''

def footer_simple(brand, cols, legal, local=None):
    colhtml = "".join(f'<div><h3>{h}</h3><ul>' + "".join(f'<li><a href="#">{x}</a></li>' for x in items) + '</ul></div>' for h, items in cols)
    loc = local or ""
    return f'''<footer class="ui-footer{' ui-footer--local' if local else ''}"><div class="wrap"><div class="ui-footer__grid">
<div><a class="ui-nav__logo" href="#">{brand}</a></div>{colhtml}{loc}</div>
<div class="ui-footer__legal"><span>{legal}</span><span><a href="#">Điều khoản</a> · <a href="#">Quyền riêng tư</a> · <a href="#" data-ui-cookie-settings>Cài đặt cookie</a></span></div></div></footer>'''

# ================= 1. Nhà hàng — warm-commerce =================
menu_items = [("Phở bò tái lăn", "Thịt bò xào gừng tỏi, nước dùng xương 12 tiếng", "75.000", ["Món bán chạy"]),
  ("Phở gà ta", "Gà ta luộc lá chanh, mỡ gà phi hành", "70.000", []), ("Phở chay nấm", "Nước dùng rau củ, nấm đùi gà, đậu hũ non", "65.000", ["Chay"]),
  ("Phở trộn", "Bánh phở, bò tái, rau thơm, lạc rang, nước sốt chua ngọt", "80.000", ["Cay vừa"]),
  ("Quẩy giòn", "Hai chiếc, chiên trong ngày", "10.000", []), ("Trà đá chanh", "Trà nhài, chanh vàng", "15.000", [])]
mi = "".join(f'<li class="mitem"><div><h3>{n}</h3><p class="muted">{d}</p>' + "".join(f' <span class="tag{" tag--ok" if t=="Chay" else ""}">{t}</span>' for t in tags) +
             f'</div><span class="price num">{p} ₫</span></li>' for n, d, p, tags in menu_items)
r_body = f'''
<header class="ui-header" data-headroom><div class="wrap"><nav class="ui-nav ui-nav--centered" aria-label="Chính">
  <ul class="ui-nav__links"><li><a class="ui-nav__link" href="#menu">Thực đơn</a></li><li><a class="ui-nav__link" href="#chi-nhanh">Chi nhánh</a></li><li><a class="ui-nav__link" href="#chuyen">Câu chuyện</a></li></ul>
  <a class="ui-nav__logo" href="#">Bếp Nhà Sen</a>
  <div class="ui-nav__end"><a class="ui-btn ui-btn--outline ui-hide-sm" href="#dat-ban">Đặt bàn</a><a id="order" class="ui-btn ui-btn--primary" href="#menu">Đặt món</a></div>
</nav></div></header>
<main id="main">
<section class="hero wrap">
  <div class="hero__text stack">
    <p class="eyebrow">Phở Nam Định · từ 1998</p>
    <h1>Phở bò Nam Định, nấu từ 4 giờ sáng</h1>
    <p class="lead">Nước dùng hầm 12 tiếng, bánh phở tráng mỗi ngày tại bếp. Đặt trực tiếp ở đây rẻ hơn app giao hàng 15%.</p>
    <div class="row"><a class="ui-btn ui-btn--primary ui-btn--lg" href="#menu">Đặt món giao tận nơi</a><a class="ui-btn ui-btn--link" href="#dat-ban">Đặt bàn cho nhóm</a></div>
    <dl class="facts"><div><dt>Hôm nay</dt><dd class="num">6:00–22:00</dd></div><div><dt>Giao trong</dt><dd>25–35 phút, Q.1 &amp; Q.3</dd></div><div><dt>Gọi</dt><dd><a href="tel:02838221234" class="num tap">028 3822 1234</a></dd></div></dl>
  </div>
  <div class="hero__img">{bowl()}</div>
</section>
<section id="menu" class="sec sec--tint"><div class="wrap menu">
  <div class="menu__head"><h2>Thực đơn</h2><p class="muted">Giá đã gồm VAT. Phí giao 15.000 ₫, miễn phí từ 200.000 ₫.</p>
    <div class="ui-chips ui-chips--scroll" role="group" aria-label="Lọc món"><button class="ui-chip" aria-pressed="false">{ics("leaf")} Chay</button><button class="ui-chip" aria-pressed="false">{ics("flame")} Cay</button><button class="ui-chip" aria-pressed="false">Dưới 70.000 ₫</button></div></div>
  <nav class="menu__cats" aria-label="Nhóm món"><a href="#menu" aria-current="true">Phở</a><a href="#menu">Ăn kèm</a><a href="#menu">Đồ uống</a></nav>
  <ul class="menu__list">{mi}</ul>
</div></section>
<section id="dat-ban" class="sec"><div class="wrap book">
  <div class="stack"><h2>Đặt bàn</h2><p class="muted">Nhóm từ 8 người vui lòng gọi trước. Giữ bàn 15 phút.</p></div>
  <form class="book__form" onsubmit="event.preventDefault();UIKit.toast('Đã giữ bàn 4 người lúc 19:00, Thứ Bảy 28/11')">
    <label class="field">Ngày<input type="date" value="2026-11-28"></label>
    <label class="field">Giờ<select><option>18:00</option><option selected>19:00</option><option>20:00</option></select></label>
    <label class="field">Số người<select><option>2</option><option selected>4</option><option>6</option></select></label>
    <button class="ui-btn ui-btn--primary ui-btn--lg">Giữ bàn</button></form>
</div></section>
<section id="chi-nhanh" class="sec sec--tint"><div class="wrap"><h2>Chi nhánh</h2><div class="locs">
  <article class="card stack"><h3>Lý Tự Trọng, Q.1</h3><p class="muted">{ics("map-pin")} 12 Lý Tự Trọng, P. Bến Nghé</p><p class="num">{ics("clock")} 6:00–22:00 hằng ngày</p><div class="row"><a class="ui-btn ui-btn--outline ui-btn--sm" href="tel:02838221234">{ics("phone")} Gọi</a><a class="ui-btn ui-btn--ghost ui-btn--sm" href="#">Chỉ đường</a></div></article>
  <article class="card stack"><h3>Võ Văn Tần, Q.3</h3><p class="muted">{ics("map-pin")} 88 Võ Văn Tần, P. Võ Thị Sáu</p><p class="num">{ics("clock")} 6:00–14:00 · 17:00–22:00</p><div class="row"><a class="ui-btn ui-btn--outline ui-btn--sm" href="tel:02839301234">{ics("phone")} Gọi</a><a class="ui-btn ui-btn--ghost ui-btn--sm" href="#">Chỉ đường</a></div></article>
</div></div></section>
<section id="chuyen" class="sec"><div class="wrap story"><p class="eyebrow">Câu chuyện</p><blockquote>“Bố tôi mở hàng phở ở Nam Định năm 1998 với một nồi nước dùng. Bây giờ vẫn là một nồi mỗi sáng, chỉ to hơn.”</blockquote><p class="muted">— Trần Gia Huy, chủ bếp</p></div></section>
</main>
{footer_simple("Bếp Nhà Sen", [("Thực đơn", ["Phở", "Ăn kèm", "Đồ uống"]), ("Hỗ trợ", ["Giao hàng", "Hoá đơn VAT", "Liên hệ"])], "© 2026 Bếp Nhà Sen (giả định cho ví dụ)",
  local='<div><h3>Giờ mở cửa</h3><dl class="ui-hours"><dt class="is-today">Hôm nay</dt><dd class="is-today">6:00–22:00</dd><dt>Cả tuần</dt><dd>6:00–22:00</dd></dl></div>')}
<div class="ui-cta-bar" data-ui-cta-bar="#order"><a class="ui-btn ui-btn--outline" href="#dat-ban">Đặt bàn</a><a class="ui-btn ui-btn--primary" href="#menu">Đặt món</a></div>'''
r_css = """
.hero { display: grid; grid-template-columns: 1.05fr 1fr; gap: var(--space-12); align-items: center; padding-block: var(--space-12) var(--space-16); }
.hero__img { aspect-ratio: 1; border-radius: var(--radius-2xl); overflow: hidden; }
.facts { display: grid; grid-template-columns: repeat(3, auto); gap: var(--space-6); margin: var(--space-8) 0 0; padding-top: var(--space-6); border-top: var(--border-width-thin) solid var(--color-border-default); }
.facts dt { font-size: var(--font-size-xs); color: var(--color-text-muted); } .facts dd { margin: var(--space-1) 0 0; font-weight: var(--font-weight-semibold); }
.menu { display: grid; grid-template-columns: 220px 1fr; gap: var(--space-4) var(--space-12); }
.menu__head { grid-column: 1 / -1; display: grid; gap: var(--space-3); }
.menu__cats { display: grid; gap: var(--space-1); align-content: start; position: sticky; top: calc(var(--ui-header-h, 64px) + var(--space-4)); }
.menu__cats a { padding: var(--space-2) var(--space-3); border-radius: var(--radius-md); color: var(--color-text-default); text-decoration: none; font-weight: var(--font-weight-medium); }
.menu__cats a[aria-current] { background: var(--color-surface-raised); box-shadow: var(--shadow-1); }
.menu__list { list-style: none; margin: 0; padding: 0; }
.mitem { display: flex; justify-content: space-between; gap: var(--space-6); padding-block: var(--space-5); border-bottom: var(--border-width-thin) dashed var(--color-border-default); }
.mitem h3 { font-family: var(--font-family-sans); } .mitem p { margin-top: var(--space-1); }
.price { font-weight: var(--font-weight-bold); white-space: nowrap; }
.book { display: grid; grid-template-columns: 1fr 2fr; gap: var(--space-8); align-items: end; }
.book__form { display: grid; grid-template-columns: repeat(3, 1fr) auto; gap: var(--space-3); align-items: end; }
.locs { display: grid; grid-template-columns: repeat(2, 1fr); gap: var(--space-6); margin-top: var(--space-6); }
.story blockquote { font-family: var(--font-family-display); font-size: clamp(var(--font-size-xl), 3vw, var(--font-size-3xl)); line-height: var(--font-line-height-snug); margin: 0 0 var(--space-4); max-width: 30ch; }
@media (max-width: 860px) { .hero, .book, .book__form, .locs { grid-template-columns: 1fr; } .hero__img { order: -1; aspect-ratio: 4 / 3; } .menu { grid-template-columns: 1fr; }
  .menu__cats { position: static; display: flex; overflow-x: auto; } .facts { grid-template-columns: 1fr 1fr; } }
"""
pages = [page("01-restaurant-warm", "Bếp Nhà Sen — Phở Nam Định", "warm-commerce", None, r_body, r_css, "nhà hàng × warm-commerce: logo giữa, CTA đặt món + đặt bàn dính, menu HTML có nhóm dính, giờ/địa chỉ trong màn đầu")]

# ================= 2. Khách sạn — luxe =================
rooms = [("Phòng Phố", "22 m² · giường đôi · cửa sổ ra phố Hàng Bạc", "2.400.000"), ("Phòng Ban công", "28 m² · ban công riêng · bồn tắm", "3.150.000"),
         ("Phòng Gác mái", "34 m² · trần gỗ · góc đọc sách", "3.600.000"), ("Căn Hiên trong", "45 m² · sân trong riêng · 2 người lớn + 1 trẻ", "4.900.000")]
rh = "".join(f'<article class="room"><button class="room__img" aria-label="{n}">{room(i, n)}</button><h3>{n}</h3><p class="muted">{d}</p><p class="num">Từ {p} ₫ / đêm</p><a class="ui-btn ui-btn--underline" href="#book">Xem phòng</a></article>' for i, (n, d, p) in enumerate(rooms))
h_body = f'''
<header class="ui-header"><div class="wrap"><nav class="ui-nav ui-nav--centered" aria-label="Chính">
  <ul class="ui-nav__links"><li><a class="ui-nav__link" href="#rooms">Phòng</a></li><li><a class="ui-nav__link" href="#">Nhà hàng</a></li><li><a class="ui-nav__link" href="#">Khu phố</a></li></ul>
  <a class="ui-nav__logo" href="#">PHỐ CỔ 1930</a>
  <div class="ui-nav__end"><a class="ui-nav__link ui-hide-sm" href="#">EN</a><a class="ui-btn ui-btn--primary" href="#book">Đặt phòng</a></div>
</nav></div></header>
<main id="main">
<section class="hhero"><div class="hhero__img">{facade("Minh hoạ: dãy nhà ống mái ngói trên phố Hàng Bạc")}</div>
  <div class="hhero__text wrap"><p class="eyebrow">Hàng Bạc, Hà Nội</p><h1>Mười hai phòng nhìn ra phố cổ</h1><p class="lead">Nhà phố 1930 phục dựng, cách Hồ Gươm 4 phút đi bộ.</p></div></section>
<form id="book" class="booking wrap" aria-label="Kiểm tra phòng trống" onsubmit="event.preventDefault();UIKit.toast('Còn 3 phòng cho 12–14/12')">
  <label class="field">Nhận phòng<input type="date" value="2026-12-12"></label><label class="field">Trả phòng<input type="date" value="2026-12-14"></label>
  <label class="field">Khách<select><option>2 người lớn</option><option>2 người lớn, 1 trẻ em</option></select></label>
  <div class="booking__price"><span class="hint">2 đêm từ</span><strong class="num">4.800.000 ₫</strong><span class="hint">đã gồm thuế, phí</span></div>
  <button class="ui-btn ui-btn--primary ui-btn--lg">Kiểm tra phòng trống</button></form>
<section id="rooms" class="sec"><div class="wrap"><div class="shead"><h2>Phòng</h2><p class="muted">Huỷ miễn phí trước 48 giờ. Bữa sáng ở sân trong, 7:00–10:30.</p></div><div class="rooms">{rh}</div></div></section>
<section class="sec sec--tint"><div class="wrap quote"><p class="eyebrow">Khách viết</p><blockquote>“Sáng mở cửa ban công là nghe tiếng rao bánh mì. Phòng nhỏ nhưng mọi thứ đều đúng chỗ.”</blockquote><p class="muted">Lê Thu Hà · ở 3 đêm, tháng 10/2026 · đánh giá trên Google Maps</p></div></section>
</main>
{footer_simple("PHỐ CỔ 1930", [("Khách sạn", ["Phòng", "Nhà hàng", "Sự kiện nhỏ"]), ("Thông tin", ["Chính sách huỷ", "Đưa đón sân bay", "Câu hỏi thường gặp"])], "© 2026 Phố Cổ 1930 (giả định cho ví dụ) · 36 Hàng Bạc, Hoàn Kiếm, Hà Nội")}'''
h_css = """
.hhero { position: relative; }
.hhero__img { height: min(56vh, 520px); overflow: hidden; }
.hhero__text { padding-block: var(--space-12) var(--space-8); max-width: var(--size-container-md); text-align: center; display: grid; justify-items: center; gap: var(--space-3); }
.hhero h1 { font-weight: var(--font-weight-regular); }
.booking { display: grid; grid-template-columns: 1fr 1fr 1.2fr auto auto; gap: var(--space-4); align-items: end; padding: var(--space-5); background: var(--color-surface-raised);
  border: var(--border-width-thin) solid var(--color-border-default); position: sticky; top: calc(var(--ui-header-h, 64px) + var(--space-2)); z-index: 20; box-shadow: var(--shadow-2); }
.booking__price { display: grid; } .booking__price strong { font-size: var(--font-size-lg); }
.shead { display: flex; justify-content: space-between; align-items: end; gap: var(--space-6); flex-wrap: wrap; margin-bottom: var(--space-8); }
.rooms { display: grid; grid-template-columns: repeat(4, 1fr); gap: var(--space-6); }
.room { display: grid; gap: var(--space-2); align-content: start; }
.room__img { aspect-ratio: 4 / 5; padding: 0; border: 0; overflow: hidden; cursor: zoom-in; background: none; margin-bottom: var(--space-2); }
.room h3 { font-weight: var(--font-weight-regular); font-size: var(--font-size-xl); }
.quote blockquote { font-family: var(--font-family-display); font-size: clamp(var(--font-size-xl), 3vw, var(--font-size-3xl)); margin: 0 0 var(--space-4); max-width: 32ch; line-height: var(--font-line-height-snug); }
@media (max-width: 1000px) { .rooms { grid-template-columns: 1fr 1fr; } .booking { grid-template-columns: 1fr 1fr; position: static; } .booking .ui-btn { grid-column: 1 / -1; } }
@media (max-width: 560px) { .rooms { grid-template-columns: none; grid-auto-flow: column; grid-auto-columns: 78%; overflow-x: auto; scroll-snap-type: x mandatory; padding-bottom: var(--space-3); } .room { scroll-snap-align: start; } .hhero__img { height: 34vh; } }
"""
pages.append(page("02-hotel-luxe", "Phố Cổ 1930 — khách sạn nhỏ ở Hàng Bạc", "luxe", None, h_body, h_css, "khách sạn × luxe: logo giữa, form đặt phòng dính có tổng giá gồm thuế, phòng 4:5 + CTA gạch chân"))

# ================= 3. Luật — editorial =================
areas = [("Tranh chấp hợp đồng thương mại", "Đàm phán, hoà giải, khởi kiện tại toà và trọng tài VIAC.", "Từ 25.000.000 ₫ / vụ việc"),
         ("Lao động & sa thải", "Rà soát hợp đồng, xử lý kỷ luật, tranh chấp với người lao động.", "Tư vấn 1 giờ: 1.500.000 ₫"),
         ("Thành lập & cơ cấu doanh nghiệp", "Đăng ký, điều lệ, góp vốn, chuyển nhượng cổ phần.", "Trọn gói từ 8.000.000 ₫"),
         ("Sở hữu trí tuệ", "Đăng ký nhãn hiệu, xử lý vi phạm trên sàn thương mại điện tử.", "Từ 4.500.000 ₫ / nhãn hiệu")]
ah = "".join(f'<li><h3>{n}</h3><p class="muted">{d}</p><p class="fee num">{f}</p></li>' for n, d, f in areas)
team = [("Nguyễn Minh Anh", "Luật sư điều hành · Trọng tài viên VIAC"), ("Phạm Quốc Bảo", "Tranh chấp lao động"), ("Võ Ngọc Lan", "Sở hữu trí tuệ")]
tm = "".join(f'<li><span class="ava" aria-hidden="true">{n.split()[-1][0]}</span><span><strong>{n}</strong><br><span class="muted">{r}</span></span></li>' for n, r in team)
l_body = f'''
<div class="ui-utility"><div class="ui-container"><a href="tel:02838223456">028 3822 3456</a><a href="#">English</a></div></div>
<header class="ui-header"><div class="wrap"><nav class="ui-nav" aria-label="Chính"><a class="ui-nav__logo" href="#">Minh &amp; Cộng sự</a>
  <ul class="ui-nav__links"><li><a class="ui-nav__link" href="#linh-vuc">Lĩnh vực</a></li><li><a class="ui-nav__link" href="#doi-ngu">Luật sư</a></li><li><a class="ui-nav__link" href="#">Phân tích</a></li><li><a class="ui-nav__link" href="#phi">Phí</a></li></ul>
  <div class="ui-nav__end"><a class="ui-btn ui-btn--primary" href="#intake">Gửi vụ việc</a></div></nav></div></header>
<main id="main">
<section class="sec lhero wrap"><div class="stack"><p class="eyebrow">Văn phòng luật · TP.HCM từ 2017</p>
  <h1>Tranh chấp hợp đồng thương mại, xử lý trong 30 ngày đầu</h1>
  <p class="lead">14 luật sư. Chúng tôi báo phí bằng văn bản trước khi nhận vụ việc, và nói thẳng khi vụ việc không đáng để kiện.</p></div>
  <form id="intake" class="card intake" onsubmit="event.preventDefault();UIKit.toast('Đã nhận. Luật sư sẽ gọi lại trong 1 ngày làm việc.')">
    <label class="field">Mô tả vụ việc của bạn<textarea required placeholder="Ví dụ: đối tác chậm thanh toán 3 đợt theo hợp đồng cung cấp thiết bị ký tháng 3/2026…"></textarea><span class="hint">Thông tin được bảo mật theo quy tắc nghề luật sư. Không cần gửi tài liệu lúc này.</span></label>
    <div class="row2"><label class="field">Họ tên<input required autocomplete="name"></label><label class="field">Số điện thoại<input type="tel" required autocomplete="tel" inputmode="tel"></label></div>
    <button class="ui-btn ui-btn--primary ui-btn--lg">Gửi cho luật sư</button></form></section>
<section id="linh-vuc" class="sec sec--tint"><div class="wrap areas"><div><h2 id="phi">Lĩnh vực và phí</h2><p class="muted">Phí cuối cùng ghi trong thư báo phí, ký trước khi bắt đầu.</p></div><ol>{ah}</ol></div></section>
<section id="doi-ngu" class="sec"><div class="wrap areas"><div><h2>Người phụ trách</h2><p class="muted">Bạn làm việc trực tiếp với luật sư, không qua trợ lý.</p></div><ul class="team">{tm}</ul></div></section>
</main>
{footer_simple("Minh &amp; Cộng sự", [("Lĩnh vực", [a[0] for a in areas[:3]]), ("Văn phòng", ["Giới thiệu", "Tuyển dụng", "Liên hệ"])], "© 2026 Công ty Luật TNHH Minh &amp; Cộng sự (giả định cho ví dụ) · Giấy phép hoạt động số 41.02.0000/TP/ĐKHĐ")}'''
l_css = """
.lhero { display: grid; grid-template-columns: 1.1fr 1fr; gap: var(--space-12); align-items: start; }
.lhero h1 { font-weight: var(--font-weight-semibold); max-width: 18ch; }
.intake { display: grid; gap: var(--space-4); box-shadow: var(--shadow-2); }
.row2 { display: grid; grid-template-columns: 1fr 1fr; gap: var(--space-3); }
.areas { display: grid; grid-template-columns: 1fr 2fr; gap: var(--space-12); }
.areas ol, .team { list-style: none; margin: 0; padding: 0; }
.areas ol li { padding-block: var(--space-6); border-top: var(--border-width-thin) solid var(--color-border-strong); display: grid; grid-template-columns: 1.2fr 1.5fr 1fr; gap: var(--space-6); }
.areas h3 { font-size: var(--font-size-xl); }
.fee { font-weight: var(--font-weight-semibold); }
.team li { display: flex; gap: var(--space-4); align-items: center; padding-block: var(--space-4); border-top: var(--border-width-thin) solid var(--color-border-default); }
.ava { width: var(--space-12); height: var(--space-12); border-radius: var(--radius-pill); display: grid; place-items: center; background: var(--color-surface-sunken); font-family: var(--font-family-display); font-size: var(--font-size-xl); }
@media (max-width: 900px) { .lhero, .areas, .areas ol li, .row2 { grid-template-columns: 1fr; } .areas ol li { gap: var(--space-2); } }
"""
pages.append(page("03-law-editorial", "Minh & Cộng sự — văn phòng luật", "editorial", None, l_body, l_css, "luật × editorial: một ô mô tả vụ việc ở hero, phí công khai theo lĩnh vực dạng danh sách (không card), luật sư phụ trách"))

# ================= 4. Từ thiện — playful =================
n_body = f'''
<header class="ui-header"><div class="wrap"><nav class="ui-nav" aria-label="Chính"><a class="ui-nav__logo" href="#">Quỹ Bát Cơm</a>
  <ul class="ui-nav__links"><li><a class="ui-nav__link" href="#tac-dong">Tác động</a></li><li><a class="ui-nav__link" href="#bao-cao">Báo cáo chi tiêu</a></li><li><a class="ui-nav__link" href="#">Điểm trường</a></li></ul>
  <div class="ui-nav__end"><a class="ui-btn ui-btn--primary ui-btn--pill" href="#ung-ho">Ủng hộ</a></div></nav></div></header>
<main id="main">
<section class="sec nhero wrap">
  <div class="stack"><p class="eyebrow">Bữa trưa cho học sinh vùng cao</p><h1>200.000 ₫ là một tuần sữa cho một em ở điểm trường Pá Ngăm</h1>
    <p class="lead">Báo cáo chi tiêu công khai mỗi quý, kiểm toán độc lập.</p><div class="nhero__img">{kids()}</div></div>
  <form id="ung-ho" class="card donate" onsubmit="event.preventDefault();UIKit.toast('Cảm ơn bạn! Biên nhận đã gửi qua email.')" aria-labelledby="dh">
    <h2 id="dh" class="dh">Ủng hộ</h2>
    <div class="seg" role="group" aria-label="Tần suất"><button type="button" aria-pressed="true">Hằng tháng</button><button type="button" aria-pressed="false">Một lần</button></div>
    <fieldset class="amounts"><legend class="ui-sr-only">Số tiền</legend>
      <label><input type="radio" name="a"> <b class="num">100.000 ₫</b><span>2 bữa trưa có thịt</span></label>
      <label><input type="radio" name="a" checked> <b class="num">200.000 ₫</b><span>1 tuần sữa cho 1 em</span></label>
      <label><input type="radio" name="a"> <b class="num">500.000 ₫</b><span>Áo ấm và ủng cho 1 em</span></label>
      <label class="field">Số khác<input inputmode="numeric" placeholder="Nhập số tiền"></label></fieldset>
    <button class="ui-btn ui-btn--primary ui-btn--pressable ui-btn--lg">Ủng hộ 200.000 ₫ mỗi tháng</button>
    <p class="hint">{ics("shield")} Huỷ bất cứ lúc nào. Thanh toán qua VietQR hoặc thẻ. Có biên nhận để khấu trừ thuế.</p></form></section>
<section id="tac-dong" class="sec sec--tint"><div class="wrap"><h2>Năm học 2025–2026</h2>
  <dl class="stats"><div><dt>Bữa trưa đã nấu</dt><dd class="num">48.320</dd></div><div><dt>Điểm trường</dt><dd class="num">17</dd></div><div><dt>Chi cho bữa ăn</dt><dd class="num">86%</dd></div></dl>
  <p class="hint">Số liệu ví dụ. Nguồn: báo cáo kiểm toán năm 2026 (trang 12).</p></div></section>
<section id="bao-cao" class="sec"><div class="wrap"><h2>Mỗi quý, tiền đi đâu</h2><table><caption class="ui-sr-only">Chi tiêu quý 3/2026</caption>
  <thead><tr><th>Khoản</th><th>Số tiền</th><th>Tỉ lệ</th></tr></thead><tbody>
  <tr><td>Thực phẩm và sữa</td><td class="num">412.600.000 ₫</td><td class="num">86%</td></tr><tr><td>Vận chuyển lên điểm trường</td><td class="num">38.400.000 ₫</td><td class="num">8%</td></tr><tr><td>Vận hành quỹ</td><td class="num">28.800.000 ₫</td><td class="num">6%</td></tr></tbody></table></div></section>
</main>
{footer_simple("Quỹ Bát Cơm", [("Quỹ", ["Giới thiệu", "Báo cáo tài chính", "Giấy phép thành lập"]), ("Tham gia", ["Tình nguyện", "Doanh nghiệp đồng hành", "Liên hệ"])], "© 2026 Quỹ Bát Cơm (giả định cho ví dụ)")}'''
n_css = """
.nhero { display: grid; grid-template-columns: 1.3fr 1fr; gap: var(--space-12); align-items: start; }
.nhero h1 { max-width: 20ch; }
.nhero__img { border-radius: var(--radius-2xl); overflow: hidden; aspect-ratio: 4 / 3; margin-top: var(--space-8); }
.donate { display: grid; gap: var(--space-4); position: sticky; top: calc(var(--ui-header-h, 64px) + var(--space-4)); box-shadow: var(--shadow-3); border-radius: var(--radius-2xl); }
.dh { font-size: var(--font-size-2xl); }
.amounts { border: 0; padding: 0; margin: 0; display: grid; gap: var(--space-2); }
.amounts > label:not(.field) { display: grid; grid-template-columns: auto auto 1fr; gap: var(--space-3); align-items: center; padding: var(--space-3) var(--space-4);
  border: var(--border-width-thick) solid var(--color-border-default); border-radius: var(--radius-lg); cursor: pointer; }
.amounts > label:has(input:checked) { border-color: var(--color-action-primary); background: var(--color-status-info-bg); }
.amounts span { color: var(--color-text-muted); font-size: var(--font-size-sm); text-align: right; }
.amounts input[type=radio] { width: var(--space-6); height: var(--space-6); margin: 0; accent-color: var(--color-action-primary); }
.stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: var(--space-6); margin: var(--space-8) 0 var(--space-4); }
.stats dt { color: var(--color-text-muted); } .stats dd { margin: 0; font-size: clamp(var(--font-size-4xl), 6vw, var(--font-size-6xl)); font-weight: var(--font-weight-bold); font-family: var(--font-family-display); }
table { margin-top: var(--space-6); } td.num, th:not(:first-child) { text-align: right; }
@media (max-width: 900px) { .nhero, .stats { grid-template-columns: 1fr; } .donate { position: static; } }
"""
pages.append(page("04-nonprofit-playful", "Quỹ Bát Cơm — bữa trưa cho học sinh vùng cao", "playful", None, n_body, n_css, "từ thiện × playful: form ủng hộ ở hero với mức gợi ý gắn tác động, số liệu có nguồn, bảng chi tiêu công khai"))

# ================= 5. Fitness — dark-tech, dark =================
classes = [("18:00", "Boxing nền tảng", "Võ Ngọc Lan", "Q.1", "3 chỗ"), ("18:30", "Boxing + sức bền", "Đặng Hoàng Nam", "Thảo Điền", "Hết chỗ"),
           ("19:00", "Kỹ thuật đấm kết hợp", "Võ Ngọc Lan", "Q.3", "7 chỗ"), ("19:45", "Boxing nền tảng", "Trần Gia Huy", "Q.1", "11 chỗ"), ("20:30", "Sparring có bảo hộ", "Đặng Hoàng Nam", "Q.3", "2 chỗ")]
rows = "".join(f'<tr><td class="num"><strong>{t}</strong></td><td>{n}<br><span class="hint">45 phút · tối đa 12 người</span></td><td>{c}</td><td>{b}</td><td><span class="tag{" tag--warn" if s=="Hết chỗ" else " tag--ok"}">{s}</span></td>'
               f'<td>{"<button class=\"ui-btn ui-btn--outline ui-btn--sm\">Vào danh sách chờ</button>" if s=="Hết chỗ" else "<button class=\"ui-btn ui-btn--tonal ui-btn--sm\">Đặt chỗ</button>"}</td></tr>' for t, n, c, b, s in classes)
f_body = f'''
<header class="ui-header" data-headroom><div class="wrap"><nav class="ui-nav" aria-label="Chính"><a class="ui-nav__logo" href="#">NHỊP BOXING</a>
  <ul class="ui-nav__links"><li><a class="ui-nav__link" href="#lich" aria-current="page">Lịch lớp</a></li><li><a class="ui-nav__link" href="#">Giá gói</a></li><li><a class="ui-nav__link" href="#">Phòng tập</a></li><li><a class="ui-nav__link" href="#faq">Người mới</a></li></ul>
  <div class="ui-nav__end"><a class="ui-nav__link ui-hide-sm" href="#">Đăng nhập</a><a id="trial" class="ui-btn ui-btn--primary" href="#lich">Đặt buổi thử</a></div></nav></div></header>
<main id="main">
<section class="sec wrap fhero"><h1>Lớp boxing 45 phút, tối đa 12 người</h1><p class="lead">3 phòng tập ở Q.1, Q.3 và Thảo Điền. Buổi đầu miễn phí, có găng và băng tay cho mượn.</p></section>
<section id="lich" class="wrap sched" aria-labelledby="lh">
  <div class="sched__bar"><h2 id="lh">Lịch hôm nay · Thứ Bảy 28/11</h2>
    <div class="ui-chips ui-chips--scroll" role="group" aria-label="Lọc lịch"><button class="ui-chip" aria-pressed="true">Hôm nay</button><button class="ui-chip" aria-pressed="false">Ngày mai</button><button class="ui-chip" aria-pressed="false">Q.1</button><button class="ui-chip" aria-pressed="false">Q.3</button><button class="ui-chip" aria-pressed="false">Thảo Điền</button><button class="ui-chip" aria-pressed="false">Người mới</button></div></div>
  <div class="tablewrap"><table><thead><tr><th>Giờ</th><th>Lớp</th><th>Huấn luyện viên</th><th>Phòng</th><th>Còn</th><th><span class="ui-sr-only">Đặt</span></th></tr></thead><tbody>{rows}</tbody></table></div></section>
<section id="faq" class="sec wrap faq"><h2>Lần đầu đi tập</h2><div>
  <details open><summary>Tôi chưa từng tập, có theo kịp không?</summary><p class="muted">Lớp “Boxing nền tảng” dành cho người mới. Huấn luyện viên chia cặp theo trình độ trong 5 phút đầu.</p></details>
  <details><summary>Cần mang gì?</summary><p class="muted">Giày thể thao sạch, nước uống, khăn. Găng và băng tay có sẵn cho buổi thử.</p></details>
  <details><summary>Huỷ chỗ thế nào?</summary><p class="muted">Huỷ trước 6 giờ không mất buổi. Huỷ muộn hơn trừ 1 buổi trong gói.</p></details></div></section>
</main>
{footer_simple("NHỊP BOXING", [("Tập", ["Lịch lớp", "Giá gói", "Tập riêng 1:1"]), ("Phòng tập", ["Q.1 · 22 Nguyễn Huệ", "Q.3 · 15 Tú Xương", "Thảo Điền · 9 Quốc Hương"])], "© 2026 Nhịp Boxing (giả định cho ví dụ)")}'''
f_css = """
.fhero { padding-bottom: var(--space-8); display: grid; gap: var(--space-5); } .fhero h1 { max-width: 16ch; text-transform: uppercase; letter-spacing: var(--font-tracking-display); line-height: var(--font-line-height-snug); } .fhero .lead { max-width: 52ch; }
.tablewrap .ui-btn { white-space: nowrap; }
.sched__bar { display: flex; justify-content: space-between; align-items: end; gap: var(--space-4); flex-wrap: wrap; margin-bottom: var(--space-4); }
.sched h2 { font-size: var(--font-size-xl); }
.tablewrap { overflow-x: auto; border: var(--border-width-thin) solid var(--color-border-default); border-radius: var(--radius-lg); }
.tablewrap td { vertical-align: middle; } .tablewrap tr:last-child td { border-bottom: 0; }
.faq { display: grid; grid-template-columns: 1fr 2fr; gap: var(--space-12); }
details { border-bottom: var(--border-width-thin) solid var(--color-border-default); padding-block: var(--space-4); }
summary { cursor: pointer; font-weight: var(--font-weight-semibold); min-height: var(--size-target-min); display: flex; align-items: center; }
details p { margin-top: var(--space-2); }
@media (max-width: 800px) { .faq { grid-template-columns: 1fr; } table th:nth-child(3), table td:nth-child(3) { display: none; } }
@media (max-width: 560px) {
  .tablewrap thead { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }
  .tablewrap tr { display: grid; grid-template-columns: auto 1fr auto; grid-template-areas: "t n s" "t r b"; column-gap: var(--space-4); row-gap: var(--space-2); align-items: center; padding: var(--space-4); border-bottom: var(--border-width-thin) solid var(--color-border-default); }
  .tablewrap tr:last-child { border-bottom: 0; }
  .tablewrap td { display: block; padding: 0; border: 0; }
  .tablewrap td:nth-child(1) { grid-area: t; align-self: start; } .tablewrap td:nth-child(2) { grid-area: n; } .tablewrap td:nth-child(4) { grid-area: r; color: var(--color-text-muted); font-size: var(--font-size-sm); }
  .tablewrap td:nth-child(5) { grid-area: s; justify-self: end; } .tablewrap td:nth-child(6) { grid-area: b; justify-self: end; }
}
"""
pages.append(page("05-fitness-darktech", "Nhịp Boxing — lịch lớp", "dark-tech", "dark", f_body, f_css, "fitness × dark-tech (tối mặc định): lịch lớp lọc được là nội dung chính, buổi thử miễn phí, FAQ người mới"))

# ================= 6. Logistics — default =================
g_body = f'''
<header class="ui-header"><div class="wrap" style="position:static"><nav class="ui-nav" aria-label="Chính"><a class="ui-nav__logo" href="#">{ic("truck")} Giao Nhanh 247</a>
  <ul class="ui-nav__links"><li class="ui-has-mega"><button class="ui-nav__link" data-ui-mega aria-expanded="false" aria-controls="mm">Dịch vụ {ics("chevron-down")}</button></li><li><a class="ui-nav__link" href="#gia">Bảng giá</a></li><li><a class="ui-nav__link" href="#">Bưu cục</a></li></ul>
  <div class="ui-nav__end"><a class="ui-nav__link ui-hide-sm" href="#">Đăng nhập</a><a class="ui-btn ui-btn--primary" href="#">Tạo đơn</a></div></nav></div>
  <div class="ui-mega" id="mm" hidden><div class="wrap ui-mega__inner">
    <div><h3>Cho shop online</h3><ul><li><a href="#">Giao nội thành 4 giờ</a></li><li><a href="#">Thu hộ COD</a></li><li><a href="#">Kết nối sàn TMĐT</a></li></ul></div>
    <div><h3>Cho doanh nghiệp</h3><ul><li><a href="#">Hàng nặng, hàng cồng kềnh</a></li><li><a href="#">Kho và đóng gói</a></li><li><a href="#">API vận đơn</a></li></ul></div>
    <div><h3>Cho tài xế</h3><ul><li><a href="#">Đăng ký chạy xe</a></li><li><a href="#">Bảng thu nhập</a></li></ul></div>
    <div class="ui-mega__feature"><strong>Phí COD 0 ₫ tới 31/12</strong><span class="muted">Áp dụng cho shop mới đăng ký.</span></div></div></div></header>
<main id="main">
<section class="track"><div class="wrap track__in">
  <h1>Tra vận đơn</h1>
  <form class="track__form" onsubmit="event.preventDefault();document.getElementById('res').hidden=false">
    <label class="field" style="flex:1">Mã vận đơn<input value="GN247-8812-3301" aria-describedby="th"></label>
    <button class="ui-btn ui-btn--primary ui-btn--lg">{ic("search")} Tra cứu</button></form>
  <p id="th" class="hint">Nhập tối đa 20 mã, cách nhau bằng dấu phẩy.</p>
  <div id="res" class="card result" aria-live="polite"><div class="row" style="justify-content:space-between"><strong class="num">GN247-8812-3301</strong><span class="tag">Đang giao</span></div>
    <ol class="tl"><li data-state="complete"><b>Đã lấy hàng</b><span class="hint num">27/11 · 16:20 · Bưu cục Tân Bình</span></li><li data-state="complete"><b>Đến kho Đà Nẵng</b><span class="hint num">28/11 · 06:05</span></li><li aria-current="step"><b>Shipper đang giao</b><span class="hint num">Dự kiến 28/11 trước 17:00 · Phạm Quốc Bảo · 0903 123 456</span></li><li><b>Đã giao</b></li></ol></div>
</div></section>
<section class="sec"><div class="wrap aud"><a class="aud__item" href="#"><span class="eyebrow">Bạn bán hàng online</span><strong>Tạo đơn hàng loạt từ file Excel, đối soát COD mỗi ngày</strong>{ic("arrow-right")}</a>
  <a class="aud__item" href="#"><span class="eyebrow">Bạn là doanh nghiệp</span><strong>Hợp đồng vận chuyển, kho, API vận đơn</strong>{ic("arrow-right")}</a>
  <a class="aud__item" href="#"><span class="eyebrow">Bạn là tài xế</span><strong>Chạy đơn gần nhà, nhận tiền mỗi tuần</strong>{ic("arrow-right")}</a></div></section>
<section id="gia" class="sec sec--tint"><div class="wrap calc"><div class="stack"><h2>Báo giá nhanh</h2><p class="muted">Giá đã gồm VAT và phụ phí xăng dầu. Không tính phí lấy hàng tại nhà.</p><div>{map_vn()}</div></div>
  <form class="card calc__form" oninput="var w=+this.w.value||0;this.querySelector('output').value=(22000+Math.max(0,w-1)*5000).toLocaleString('vi-VN')+' ₫'">
    <label class="field">Gửi từ<select><option>TP.HCM</option><option>Hà Nội</option></select></label><label class="field">Gửi đến<select><option>Đà Nẵng</option><option>Hà Nội</option></select></label>
    <label class="field">Khối lượng (kg)<input name="w" type="number" min="0.1" step="0.1" value="2" inputmode="decimal"></label>
    <div class="calc__out"><span class="hint">Phí dự kiến · giao 2–3 ngày</span><output class="num">27.000 ₫</output></div><button class="ui-btn ui-btn--primary ui-btn--lg">Tạo đơn với giá này</button></form></div></section>
</main>
{footer_simple("Giao Nhanh 247", [("Dịch vụ", ["Giao nội thành", "Giao liên tỉnh", "Thu hộ COD"]), ("Hỗ trợ", ["Tra vận đơn", "Khiếu nại", "Tổng đài 1900 2470"])], "© 2026 Giao Nhanh 247 (giả định cho ví dụ)")}'''
g_css = """
.track { background: var(--color-bg-subtle); padding-block: var(--space-12) var(--space-16); }
.track__in { max-width: var(--size-container-md); display: grid; gap: var(--space-4); }
.track__form { display: flex; gap: var(--space-3); align-items: end; }
.track__form input { font-size: var(--font-size-lg); min-height: var(--size-control-lg); font-family: var(--font-family-mono); width: 100%; min-width: 0; box-sizing: border-box; }
.track__form .field { min-width: 0; }
.result { display: grid; gap: var(--space-4); box-shadow: var(--shadow-2); }
.tl { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-4); }
.tl li { display: grid; padding-left: var(--space-8); position: relative; color: var(--color-text-muted); }
.tl li::before { content: ""; position: absolute; left: var(--space-1); top: var(--space-1); width: var(--space-4); height: var(--space-4); border-radius: var(--radius-pill); border: var(--border-width-thick) solid var(--color-border-strong); background: var(--color-surface-default); }
.tl li[data-state=complete] { color: var(--color-text-default); } .tl li[data-state=complete]::before { background: var(--color-status-success); border-color: var(--color-status-success); }
.tl li[aria-current] { color: var(--color-text-default); } .tl li[aria-current]::before { border-color: var(--color-action-primary); box-shadow: 0 0 0 var(--space-1) var(--color-status-info-bg); }
.aud { display: grid; grid-template-columns: repeat(3, 1fr); gap: 0; border-top: var(--border-width-thin) solid var(--color-border-default); }
.aud__item { display: grid; gap: var(--space-2); padding: var(--space-6) var(--space-6) var(--space-6) 0; color: var(--color-text-default); text-decoration: none; border-bottom: var(--border-width-thin) solid var(--color-border-default); }
.aud__item + .aud__item { padding-left: var(--space-6); border-left: var(--border-width-thin) solid var(--color-border-default); }
.aud__item strong { font-size: var(--font-size-lg); line-height: var(--font-line-height-snug); } .aud__item:hover strong { text-decoration: underline; }
.calc { display: grid; grid-template-columns: 1fr 1fr; gap: var(--space-12); align-items: start; }
.calc .art { max-width: 360px; display: block; }
.calc__form { display: grid; grid-template-columns: 1fr 1fr; gap: var(--space-4); box-shadow: var(--shadow-2); }
.calc__form > :nth-child(3), .calc__out, .calc__form .ui-btn { grid-column: 1 / -1; }
.calc__out { display: flex; justify-content: space-between; align-items: baseline; padding-top: var(--space-4); border-top: var(--border-width-thin) solid var(--color-border-subtle); }
.calc__out output { font-size: var(--font-size-3xl); font-weight: var(--font-weight-bold); }
@media (max-width: 860px) { .aud, .calc { grid-template-columns: 1fr; } .aud__item + .aud__item { padding-left: 0; border-left: 0; } .track__form { flex-direction: column; align-items: stretch; } }
"""
pages.append(page("06-logistics-default", "Giao Nhanh 247 — tra vận đơn", "default", None, g_body, g_css, "logistics × default: ô tra vận đơn là hero, kết quả có timeline, lối vào theo đối tượng, báo giá tính ngay"))

# ================= 7. Ô tô — dark-tech, light =================
a_body = f'''
<header class="ui-header"><div class="wrap"><nav class="ui-nav" aria-label="Chính"><a class="ui-nav__logo" href="#">LẠC HỒNG EV</a>
  <ul class="ui-nav__links"><li><a class="ui-nav__link" href="#">Mẫu xe</a></li><li><a class="ui-nav__link" href="#" aria-current="page">Cấu hình</a></li><li><a class="ui-nav__link" href="#">Trạm sạc</a></li></ul>
  <div class="ui-nav__end"><a class="ui-btn ui-btn--outline" href="#">{ics("map-pin")} Tìm đại lý</a></div></nav></div></header>
<main id="main" class="cfg">
  <div class="cfg__stage"><p class="eyebrow">LH5 · SUV 5 chỗ</p><div class="cfg__car">{car()}</div>
    <dl class="specs"><div><dt>Quãng đường</dt><dd class="num">468 km</dd></div><div><dt>0–100 km/h</dt><dd class="num">6,9 giây</dd></div><div><dt>Sạc 10–70%</dt><dd class="num">24 phút</dd></div></dl></div>
  <form class="cfg__panel" aria-label="Cấu hình xe">
    <h1>Cấu hình xe của bạn</h1>
    <fieldset><legend>Phiên bản</legend>
      <label class="opt"><input type="radio" name="v" checked><span><b>Tiêu chuẩn</b><span class="hint">Pin 75 kWh · 1 mô-tơ</span></span><span class="num">899.000.000 ₫</span></label>
      <label class="opt"><input type="radio" name="v"><span><b>Mở rộng</b><span class="hint">Pin 90 kWh · 2 mô-tơ AWD</span></span><span class="num">1.049.000.000 ₫</span></label></fieldset>
    <fieldset><legend>Màu ngoại thất · <span class="muted">Xanh Hạ Long</span></legend><div class="swatches">
      <label><input type="radio" name="c" checked aria-label="Xanh Hạ Long"><span style="background:var(--color-data-1)"></span></label><label><input type="radio" name="c" aria-label="Đỏ gạch"><span style="background:var(--color-data-4)"></span></label>
      <label><input type="radio" name="c" aria-label="Trắng ngà, thêm 12.000.000 ₫"><span style="background:var(--color-surface-raised)"></span></label><label><input type="radio" name="c" aria-label="Đen tuyền"><span style="background:var(--color-text-default)"></span></label></div></fieldset>
    <fieldset><legend>Mâm</legend><div class="ui-chips"><button type="button" class="ui-chip" aria-pressed="true">19 inch</button><button type="button" class="ui-chip" aria-pressed="false">20 inch · +18.000.000 ₫</button></div></fieldset>
    <div class="sum"><div><span class="hint">Giá lăn bánh tạm tính (TP.HCM)</span><strong class="num">986.400.000 ₫</strong><span class="hint">hoặc trả góp từ 14.900.000 ₫/tháng</span></div>
      <div class="row"><button type="button" class="ui-btn ui-btn--primary ui-btn--lg">Đặt lái thử</button><button type="button" class="ui-btn ui-btn--outline ui-btn--lg">Lưu cấu hình</button></div></div>
  </form>
</main>'''
a_css = """
.cfg { display: grid; grid-template-columns: 1.6fr 1fr; min-height: calc(100vh - var(--ui-header-h, 64px)); }
.cfg__stage { background: var(--color-bg-subtle); padding: var(--space-8) var(--space-gutter); display: grid; align-content: center; gap: var(--space-6); }
.cfg__car { max-width: 900px; }
.specs { display: grid; grid-template-columns: repeat(3, auto); gap: var(--space-8); margin: 0; justify-content: start; }
.specs dt { font-size: var(--font-size-xs); color: var(--color-text-muted); } .specs dd { margin: 0; font-size: var(--font-size-2xl); font-weight: var(--font-weight-semibold); font-family: var(--font-family-mono); }
.cfg__panel { padding: var(--space-8) var(--space-6) 0; display: grid; gap: var(--space-6); align-content: start; border-left: var(--border-width-thin) solid var(--color-border-default); max-height: calc(100vh - var(--ui-header-h, 64px)); overflow-y: auto; position: sticky; top: var(--ui-header-h, 64px); }
.cfg__panel h1 { font-size: var(--font-size-2xl); }
fieldset { border: 0; padding: 0; margin: 0; display: grid; gap: var(--space-2); } legend { font-weight: var(--font-weight-semibold); margin-bottom: var(--space-2); font-size: var(--font-size-sm); }
.opt { display: grid; grid-template-columns: auto 1fr auto; gap: var(--space-3); align-items: center; padding: var(--space-4); border: var(--border-width-thin) solid var(--color-border-default); border-radius: var(--radius-md); cursor: pointer; }
.opt > span:nth-child(2) { display: grid; } .opt:has(input:checked) { border-color: var(--color-text-default); box-shadow: inset 0 0 0 1px var(--color-text-default); }
.opt input { margin: 0; accent-color: var(--color-action-primary); }
.swatches { display: flex; gap: var(--space-3); } .swatches label { position: relative; }
.swatches input { position: absolute; opacity: 0; inset: 0; margin: 0; cursor: pointer; }
.swatches span { display: block; width: var(--space-10); height: var(--space-10); border-radius: var(--radius-pill); border: var(--border-width-thin) solid var(--color-border-strong); }
.swatches input:checked + span { box-shadow: 0 0 0 var(--space-1) var(--color-bg-default), 0 0 0 calc(var(--space-1) + 2px) var(--color-text-default); }
.swatches input:focus-visible + span { outline: var(--focus-width) solid var(--color-focus-ring); outline-offset: var(--space-2); }
.sum { position: sticky; bottom: 0; background: var(--color-bg-default); padding: var(--space-4) 0 var(--space-6); border-top: var(--border-width-thin) solid var(--color-border-default); display: grid; gap: var(--space-4); }
.sum > div:first-child { display: grid; } .sum strong { font-size: var(--font-size-3xl); }
@media (max-width: 960px) { .cfg { grid-template-columns: 1fr; } .cfg__panel { position: static; max-height: none; border-left: 0; } .specs { grid-template-columns: repeat(3, 1fr); gap: var(--space-4); } .specs dd { font-size: var(--font-size-lg); } }
"""
pages.append(page("07-auto-configurator-darktech", "Lạc Hồng EV — cấu hình LH5", "dark-tech", "light", a_body, a_css, "ô tô × dark-tech (sáng): ảnh xe lớn bên trái, panel tuỳ chọn ≤ 2 cấp, giá lăn bánh dính đáy, đặt lái thử + tìm đại lý"))

# ================= 8. Dịch vụ công — clinical =================
s_body = f'''
<div class="ui-announce" role="region" aria-label="Thông báo"><span><b>THỬ NGHIỆM</b> · Dịch vụ mới. <a class="tap" href="#">Góp ý</a> để chúng tôi cải thiện.</span></div>
<header class="ui-header"><div class="wrap"><nav class="ui-nav" aria-label="Chính"><a class="ui-nav__logo" href="#">{ic("shield")} Cổng dịch vụ công (mẫu)</a><div class="ui-nav__end"><a class="ui-nav__link" href="#">Đăng xuất</a></div></nav></div></header>
<main id="main" class="wrap gov">
  <a class="back" href="#">{ics("chevron-left")} Quay lại</a>
  <p class="eyebrow">Đăng ký tạm trú · Bước 3/5</p>
  <ol class="ui-stepper" aria-label="Tiến độ hồ sơ"><li data-state="complete">Người đăng ký</li><li data-state="complete">Chỗ ở</li><li aria-current="step">Thời hạn</li><li>Giấy tờ</li><li>Kiểm tra</li></ol>
  <div class="errsum" role="alert" tabindex="-1"><h2>Có 1 lỗi cần sửa</h2><ul><li><a href="#den">Ngày kết thúc phải sau ngày bắt đầu</a></li></ul></div>
  <form class="stack q" novalidate onsubmit="event.preventDefault()">
    <h1>Bạn tạm trú ở địa chỉ này trong bao lâu?</h1>
    <p class="muted">Tối đa 2 năm. Bạn có thể gia hạn trước khi hết hạn.</p>
    <fieldset class="dates"><legend class="field">Từ ngày<span class="hint">Ví dụ: 01 12 2026</span></legend>
      <label class="field">Ngày<input inputmode="numeric" value="01" size="2"></label><label class="field">Tháng<input inputmode="numeric" value="12" size="2"></label><label class="field">Năm<input inputmode="numeric" value="2026" size="4"></label></fieldset>
    <fieldset class="dates err" id="den"><legend class="field">Đến ngày</legend><p class="errmsg">{ics("alert")} Ngày kết thúc phải sau ngày bắt đầu</p>
      <label class="field">Ngày<input inputmode="numeric" value="30" size="2" aria-invalid="true"></label><label class="field">Tháng<input inputmode="numeric" value="11" size="2" aria-invalid="true"></label><label class="field">Năm<input inputmode="numeric" value="2026" size="4" aria-invalid="true"></label></fieldset>
    <div class="row"><button class="ui-btn ui-btn--primary ui-btn--lg">Tiếp tục</button><a class="ui-btn ui-btn--link" href="#">Lưu và làm tiếp sau</a></div>
  </form>
  <aside class="help"><h2>Cần hỗ trợ?</h2><p class="muted">Tổng đài 1900 xxxx (miễn phí), 7:30–17:00 các ngày làm việc. Mã hồ sơ của bạn: <b class="num">TT-2026-118204</b></p></aside>
</main>'''
s_css = """
.gov { max-width: 720px; padding-block: var(--space-6) var(--space-16); display: grid; gap: var(--space-6); }
.back { display: inline-flex; align-items: center; gap: var(--space-1); min-height: var(--size-target-min); color: var(--color-text-default); }
.gov h1 { font-size: var(--font-size-3xl); }
.errsum { border: var(--border-width-heavy) solid var(--color-status-danger); padding: var(--space-5); border-radius: var(--radius-sm); }
.errsum h2 { font-size: var(--font-size-lg); } .errsum ul { margin: var(--space-2) 0 0; padding-left: var(--space-5); } .errsum a { color: var(--color-status-danger-text); font-weight: var(--font-weight-semibold); }
.dates { border: 0; padding: 0; margin: 0; display: flex; gap: var(--space-3); flex-wrap: wrap; align-items: end; }
.dates legend { width: 100%; margin-bottom: var(--space-2); font-size: var(--font-size-md); font-weight: var(--font-weight-semibold); }
.dates .field input { width: 6ch; text-align: center; } .dates .field:last-of-type input { width: 8ch; }
.ui-nav__end a { white-space: nowrap; }
.err { border-left: var(--border-width-heavy) solid var(--color-status-danger); padding-left: var(--space-4); }
.errmsg { width: 100%; color: var(--color-status-danger-text); font-weight: var(--font-weight-semibold); display: flex; gap: var(--space-2); align-items: center; }
.err input { border-color: var(--color-status-danger); border-width: var(--border-width-thick); }
.help { border-top: var(--border-width-thin) solid var(--color-border-default); padding-top: var(--space-6); } .help h2 { font-size: var(--font-size-lg); margin-bottom: var(--space-2); }
"""
pages.append(page("08-gov-service-clinical", "Đăng ký tạm trú — Cổng dịch vụ công (mẫu)", "clinical", None, s_body, s_css, "dịch vụ công × clinical: một câu hỏi mỗi trang, tóm tắt lỗi đầu trang, lỗi inline nói cách sửa, lưu và làm tiếp"))

# index
items = "".join(f'<li><a href="{p}/index.html">{p}</a></li>' for p in pages)
(H / "index.html").write_text(f'<!doctype html><html lang="vi"><meta charset="utf-8"><title>Golden screens</title><body style="font-family:system-ui;padding:2rem"><h1>Golden screens</h1><ul>{items}</ul><p>Ảnh chụp: <code>shots/</code>. Điểm: <code>SCORES.md</code>.</p></body></html>', encoding="utf-8")
print("\n".join(pages))
