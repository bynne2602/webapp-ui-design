"""Sinh index.html của kit gallery (nhúng icons.svg inline để chạy được qua file://)."""
from pathlib import Path
H = Path(__file__).resolve().parent
KIT = H.parents[1] / "skill" / "kit"
sprite = (KIT / "icons.svg").read_text(encoding="utf-8")
def ic(n, cls="ui-icon"): return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{n}"/></svg>'
def art(i, label):
    # minh hoạ tự vẽ: phong cảnh/món ăn trừu tượng bằng màu data token
    shapes = [
      '<rect width="400" height="500" fill="var(--color-surface-sunken)"/><circle cx="290" cy="130" r="60" fill="var(--color-data-3)"/><path d="M0 380 L120 250 L220 340 L300 270 L400 360 V500 H0Z" fill="var(--color-data-2)"/><path d="M0 430 L160 330 L400 450 V500 H0Z" fill="var(--color-data-1)"/>',
      '<rect width="400" height="500" fill="var(--color-surface-sunken)"/><circle cx="200" cy="260" r="150" fill="var(--color-surface-raised)"/><circle cx="200" cy="260" r="110" fill="var(--color-data-3)"/><circle cx="160" cy="230" r="28" fill="var(--color-data-4)"/><circle cx="240" cy="290" r="22" fill="var(--color-data-6)"/><circle cx="230" cy="215" r="14" fill="var(--color-data-2)"/>',
      '<rect width="400" height="500" fill="var(--color-surface-sunken)"/><rect x="60" y="160" width="280" height="230" rx="6" fill="var(--color-surface-raised)"/><rect x="90" y="200" width="100" height="140" fill="var(--color-data-1)"/><rect x="210" y="200" width="100" height="70" fill="var(--color-data-2)"/><path d="M40 170 L200 70 L360 170Z" fill="var(--color-data-5)"/>',
      '<rect width="400" height="500" fill="var(--color-surface-sunken)"/><path d="M0 300 C100 240 300 360 400 300 V500 H0Z" fill="var(--color-data-1)"/><path d="M0 360 C120 320 260 420 400 360 V500 H0Z" fill="var(--color-data-2)"/><circle cx="110" cy="140" r="44" fill="var(--color-data-3)"/>',
      '<rect width="400" height="500" fill="var(--color-surface-sunken)"/><rect x="150" y="120" width="100" height="260" rx="50" fill="var(--color-data-4)"/><rect x="80" y="200" width="70" height="180" rx="35" fill="var(--color-data-6)"/><rect x="250" y="230" width="70" height="150" rx="35" fill="var(--color-data-1)"/>',
      '<rect width="400" height="500" fill="var(--color-surface-sunken)"/><g fill="var(--color-data-2)"><circle cx="100" cy="150" r="40"/><circle cx="200" cy="150" r="40"/><circle cx="300" cy="150" r="40"/></g><g fill="var(--color-data-5)"><circle cx="150" cy="260" r="40"/><circle cx="250" cy="260" r="40"/></g><circle cx="200" cy="370" r="40" fill="var(--color-data-3)"/>',
    ]
    return f'<svg viewBox="0 0 400 500" role="img" aria-label="{label}" preserveAspectRatio="xMidYMid slice">{shapes[i % len(shapes)]}</svg>'
PRESETS = ["default","minimal","fintech-trust","glass","brutalist","editorial","warm-commerce","dark-tech","playful","clinical","luxe"]
opts = "".join(f'<option value="{p}">{p}</option>' for p in PRESETS)
gal_labels = ["Đồi chè buổi sớm","Bát phở nhìn từ trên","Nhà sàn mái dốc","Sóng biển chiều","Ba cột đèn lồng","Mẹt bánh trôi"]
gallery = "".join(f'<button type="button" aria-label="{l}">{art(i,l)}</button>' for i, l in enumerate(gal_labels))
html = f'''<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Kit gallery — webapp-ui-design</title>
<link id="tokens" rel="stylesheet" href="../../tokens/exports/default/tokens.css">
<link rel="stylesheet" href="../../skill/kit/kit.css">
<style>
  body {{ margin: 0; }}
  main section {{ padding-block: var(--space-12); border-bottom: var(--border-width-thin) solid var(--color-border-subtle); }}
  main h2 {{ font-size: var(--font-size-2xl); margin: 0 0 var(--space-2); line-height: var(--font-line-height-snug); }}
  .lede {{ color: var(--color-text-muted); margin: 0 0 var(--space-6); max-width: 68ch; }}
  .row {{ display: flex; flex-wrap: wrap; gap: var(--space-3); align-items: center; }}
  .demo {{ border: var(--border-width-thin) solid var(--color-border-default); border-radius: var(--radius-lg); overflow: hidden; background: var(--color-bg-default); margin-top: var(--space-6); position: relative; }}
  .demo__label {{ font-size: var(--font-size-xs); color: var(--color-text-muted); padding: var(--space-2) var(--space-4); background: var(--color-surface-sunken); border-bottom: var(--border-width-thin) solid var(--color-border-subtle); }}
  .demo .ui-header {{ position: relative; }}
  .hero-photo {{ background: var(--color-surface-sunken); color: var(--color-text-default); min-height: 220px; display: grid; place-items: end start; padding: var(--space-6) var(--space-gutter); }}
  .hero-photo p {{ margin: 0; font-size: var(--font-size-3xl); font-family: var(--font-family-display); font-weight: var(--font-weight-bold); }}
  .toolbar {{ position: sticky; top: 0; z-index: 90; background: var(--color-surface-raised); border-bottom: var(--border-width-thin) solid var(--color-border-default); }}
  .toolbar .ui-container {{ display: flex; gap: var(--space-4); align-items: center; min-height: var(--size-control-lg); flex-wrap: wrap; font-size: var(--font-size-sm); }}
  .toolbar label {{ display: flex; gap: var(--space-2); align-items: center; }}
  .toolbar select {{ font: inherit; min-height: var(--size-control-sm); padding: 0 var(--space-2); border-radius: var(--radius-sm); border: var(--border-width-thin) solid var(--color-border-default); background: var(--color-surface-default); color: inherit; }}
  .grid2 {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: var(--space-6); }}
  .file {{ display: flex; gap: var(--space-3); align-items: center; padding: var(--space-3) var(--space-4); border: var(--border-width-thin) solid var(--color-border-default); border-radius: var(--radius-md); background: var(--color-surface-default); }}
  .file small {{ color: var(--color-text-muted); display: block; }}
  .ui-root h1 {{ font-size: var(--font-size-4xl); line-height: var(--font-line-height-tight); letter-spacing: var(--font-tracking-tight); margin: var(--space-10) 0 var(--space-2); font-family: var(--font-family-display); }}
  form.inline {{ display: flex; gap: var(--space-2); flex-wrap: wrap; }}
  .field {{ display: grid; gap: var(--space-1); font-size: var(--font-size-sm); }}
  .field input {{ font: inherit; min-height: var(--input-height); padding: 0 var(--space-3); border-radius: var(--input-radius); border: var(--border-width-thin) solid var(--input-border); background: var(--input-bg); color: var(--color-text-default); }}
  .chk {{ display: flex; gap: var(--space-2); align-items: flex-start; font-size: var(--font-size-sm); color: var(--color-text-muted); }}
  .chk input {{ width: var(--space-5); height: var(--space-5); margin: 0; }}
</style>
</head>
<body class="ui-root" data-uid-ignore="multiple-primary-cta"><!-- trang trưng bày: cố ý có nhiều nút primary -->
{sprite}
<a class="ui-skip" href="#main">Bỏ qua tới nội dung</a>
<div class="toolbar"><div class="ui-container">
  <strong>Kit gallery</strong>
  <label>Hướng thiết kế <select id="preset">{opts}</select></label>
  <label>Giao diện <select id="theme"><option value="">Theo hệ thống</option><option value="light">Sáng</option><option value="dark">Tối</option><option value="high-contrast">Tương phản cao</option></select></label>
</div></div>

<main id="main" class="ui-container">
  <h1>Bộ component dùng token</h1>
  <p class="lede">Mọi màu, khoảng cách, bo góc lấy từ <code>tokens.css</code>. Đổi hướng thiết kế ở thanh trên để xem cùng một bộ component ở 11 preset. Hành vi (popup, menu, header dính) nằm trong <code>kit.js</code>.</p>

  <section id="buttons" aria-labelledby="h-btn">
    <h2 id="h-btn">Nút</h2>
    <p class="lede">Một trang chỉ nên dùng một kiểu nút chính. Balloon, 3D, brutal là lựa chọn theo hướng thiết kế, không trộn với nhau.</p>
    <div class="row">
      <button class="ui-btn ui-btn--primary">Tạo dự án</button>
      <button class="ui-btn">Lưu nháp</button>
      <button class="ui-btn ui-btn--tonal">Xem trước</button>
      <button class="ui-btn ui-btn--outline">Xuất file</button>
      <button class="ui-btn ui-btn--ghost">Huỷ</button>
      <button class="ui-btn ui-btn--danger">Xoá dự án</button>
      <button class="ui-btn ui-btn--link">Tìm hiểu thêm</button>
      <button class="ui-btn ui-btn--primary" aria-busy="true">Đang lưu</button>
      <button class="ui-btn ui-btn--primary" disabled>Đã gửi</button>
      <button class="ui-btn ui-btn--icon ui-btn--ghost" aria-label="Tìm kiếm">{ic("search")}</button>
    </div>
    <div class="row" style="margin-top:var(--space-6)">
      <a class="ui-btn ui-btn--primary ui-btn--arrow ui-btn--lg" href="#pricing">Xem bảng giá {ic("arrow-right")}</a>
      <button class="ui-btn ui-btn--primary ui-btn--pill ui-btn--lg">Bắt đầu học</button>
      <button class="ui-btn ui-btn--primary ui-btn--pressable ui-btn--lg">Kiểm tra</button>
      <button class="ui-btn ui-btn--balloon">Nhận quà</button>
      <button class="ui-btn ui-btn--brutal ui-btn--lg">Đăng ký sự kiện</button>
      <button class="ui-btn ui-btn--primary ui-btn--sheen ui-btn--lg">Dùng thử 14 ngày</button>
      <button class="ui-btn ui-btn--outline ui-btn--magnetic ui-btn--lg">Liên hệ studio</button>
      <a class="ui-btn ui-btn--underline" href="#rooms">Khám phá phòng</a>
      <span class="ui-btn-group"><button class="ui-btn ui-btn--primary">Lưu</button><button class="ui-btn ui-btn--primary ui-btn--icon" data-ui-menu popovertarget="save-menu" aria-haspopup="menu" aria-expanded="false" aria-label="Tuỳ chọn lưu khác">{ic("chevron-down")}</button></span>
    </div>
    <div id="save-menu" class="ui-menu" popover role="menu" aria-label="Tuỳ chọn lưu">
      <button role="menuitem">Lưu và gửi duyệt</button><button role="menuitem">Lưu thành mẫu</button><hr><button role="menuitem">Lưu bản sao</button>
    </div>
  </section>

  <section aria-labelledby="h-chip">
    <h2 id="h-chip">Chip lọc</h2>
    <div class="ui-chips ui-chips--scroll" role="group" aria-label="Lọc món">
      <button class="ui-chip" aria-pressed="true">{ic("leaf","ui-icon ui-icon--sm")} Món chay</button>
      <button class="ui-chip" aria-pressed="false">{ic("flame","ui-icon ui-icon--sm")} Cay</button>
      <button class="ui-chip" aria-pressed="false">Không gluten</button>
      <button class="ui-chip" aria-pressed="false">Dưới 100.000 ₫</button>
      <button class="ui-chip" aria-pressed="false">Món mới</button>
    </div>
  </section>

  <section aria-labelledby="h-nav">
    <h2 id="h-nav">Header, mega menu, thanh thông báo</h2>
    <p class="lede">Thêm <code>data-headroom</code> vào <code>.ui-header</code> để header ẩn khi cuộn xuống và hiện khi cuộn lên. Mega menu mở bằng click hoặc hover sau 0,5 giây.</p>
    <div class="demo"><div class="demo__label">Classic + dải thông báo + mega menu (TMĐT nội thất)</div>
      <div class="ui-announce" id="announce" role="region" aria-label="Thông báo">
        <span>Còn 120.000 ₫ nữa để được miễn phí giao hàng</span><span class="ui-announce__meter" aria-hidden="true" style="--p:70%"><i></i></span>
        <button class="ui-announce__close" aria-label="Đóng thông báo" onclick="this.parentNode.hidden=true">{ic("close","ui-icon ui-icon--sm")}</button>
      </div>
      <header class="ui-header" style="position:relative"><div class="ui-container" style="position:static">
        <nav class="ui-nav" aria-label="Chính">
          <a class="ui-nav__logo" href="#">Gỗ Mộc</a>
          <ul class="ui-nav__links">
            <li class="ui-has-mega"><button class="ui-nav__link" data-ui-mega aria-expanded="false" aria-controls="mega-1">Sản phẩm {ic("chevron-down","ui-icon ui-icon--sm")}</button></li>
            <li><a class="ui-nav__link" href="#">Phòng mẫu</a></li>
            <li><a class="ui-nav__link" href="#" aria-current="page">Ưu đãi</a></li>
            <li><a class="ui-nav__link" href="#">Cửa hàng</a></li>
          </ul>
          <div class="ui-nav__end">
            <button class="ui-btn ui-btn--ghost ui-btn--icon" aria-label="Tìm kiếm">{ic("search")}</button>
            <button class="ui-btn ui-btn--ghost ui-btn--icon" aria-label="Giỏ hàng, 2 sản phẩm">{ic("cart")}</button>
            <button class="ui-btn ui-btn--ghost ui-btn--icon ui-nav__toggle" data-ui-menu-toggle aria-expanded="false" aria-controls="mmenu" aria-label="Mở menu">{ic("menu")}</button>
          </div>
        </nav></div>
        <div class="ui-mega" id="mega-1" hidden><div class="ui-container ui-mega__inner">
          <div><h3>Phòng khách</h3><ul><li><a href="#">Sofa <small>Vải, da, góc chữ L</small></a></li><li><a href="#">Bàn trà</a></li><li><a href="#">Kệ TV</a></li><li><a href="#">Xem tất cả phòng khách</a></li></ul></div>
          <div><h3>Phòng ngủ</h3><ul><li><a href="#">Giường <small>1m6, 1m8, có ngăn kéo</small></a></li><li><a href="#">Tủ quần áo</a></li><li><a href="#">Bàn trang điểm</a></li><li><a href="#">Xem tất cả phòng ngủ</a></li></ul></div>
          <div><h3>Bếp &amp; ăn</h3><ul><li><a href="#">Bàn ăn 4–8 ghế</a></li><li><a href="#">Ghế ăn</a></li><li><a href="#">Tủ bếp</a></li><li><a href="#">Xem tất cả bếp</a></li></ul></div>
          <div class="ui-mega__feature">{art(2,"Bộ sưu tập gỗ sồi")}<strong>Bộ sưu tập gỗ sồi 2026</strong><span class="lede" style="margin:0">Hoàn thiện dầu tự nhiên, bảo hành 5 năm.</span></div>
        </div></div>
      </header>
      <div id="mmenu" class="ui-mobile-menu" hidden>
        <div class="row" style="justify-content:space-between"><strong>Gỗ Mộc</strong><button class="ui-btn ui-btn--ghost ui-btn--icon" data-ui-menu-close aria-label="Đóng menu">{ic("close")}</button></div>
        <h3>Sản phẩm</h3><a href="#">Phòng khách</a><a href="#">Phòng ngủ</a><a href="#">Bếp &amp; ăn</a>
        <h3>Khám phá</h3><a href="#">Phòng mẫu</a><a href="#">Ưu đãi</a><a href="#">Cửa hàng</a>
      </div>
      <div class="hero-photo"><p>Nội dung trang…</p></div>
    </div>

    <div class="demo"><div class="demo__label">Logo giữa (nhà hàng, khách sạn)</div>
      <header class="ui-header"><div class="ui-container"><nav class="ui-nav ui-nav--centered" aria-label="Chính (mẫu logo giữa)">
        <ul class="ui-nav__links"><li><a class="ui-nav__link" href="#">Thực đơn</a></li><li><a class="ui-nav__link" href="#">Câu chuyện</a></li><li><a class="ui-nav__link" href="#">Chi nhánh</a></li></ul>
        <a class="ui-nav__logo" href="#">Bếp Nhà Sen</a>
        <div class="ui-nav__end"><a class="ui-nav__link ui-hide-sm" href="tel:0281234567">{ic("phone","ui-icon ui-icon--sm")} 028 1234 567</a><a class="ui-btn ui-btn--primary" href="#book">Đặt bàn</a></div>
      </nav></div></header>
    </div>

    <div class="demo"><div class="demo__label">Pill nổi (agency, sản phẩm tiêu dùng) + dải tiện ích (ngân hàng, dịch vụ công)</div>
      <div class="ui-utility"><div class="ui-container"><a href="#">Hỗ trợ 1900 1234</a><a href="#">English</a><a href="#">Đăng nhập</a></div></div>
      <header class="ui-header ui-header--pill"><div class="ui-container"><nav class="ui-nav" aria-label="Chính (mẫu pill)">
        <a class="ui-nav__logo" href="#">Nhịp</a>
        <ul class="ui-nav__links"><li><a class="ui-nav__link" href="#">Dự án</a></li><li><a class="ui-nav__link" href="#">Dịch vụ</a></li><li><a class="ui-nav__link" href="#">Nhật ký</a></li></ul>
        <div class="ui-nav__end"><a class="ui-btn ui-btn--primary ui-btn--pill" href="#">Bắt đầu dự án</a></div>
      </nav></div></header>
      <div style="height:var(--space-6)"></div>
    </div>
  </section>

  <section aria-labelledby="h-menu">
    <h2 id="h-menu">Menu thả xuống và menu ngữ cảnh</h2>
    <div class="grid2">
      <div class="file"><span>{ic("mail")}</span><span style="flex:1">Hợp đồng thuê văn phòng.pdf<small>Cập nhật 28/11/2026 · 2,4 MB</small></span>
        <button class="ui-btn ui-btn--ghost ui-btn--icon" data-ui-menu popovertarget="file-menu" aria-haspopup="menu" aria-expanded="false" aria-label="Thao tác với tệp">{ic("more")}</button></div>
      <div class="file" tabindex="0" data-ui-contextmenu="ctx-menu" aria-label="Báo cáo quý 3, bấm chuột phải hoặc Shift+F10 để mở thao tác"><span>{ic("calendar")}</span><span>Báo cáo quý 3.xlsx<small>Chuột phải hoặc Shift+F10</small></span></div>
    </div>
    <div id="file-menu" class="ui-menu" popover role="menu" aria-label="Thao tác với tệp">
      <button role="menuitem">{ic("edit","ui-icon ui-icon--sm")} Đổi tên <kbd>F2</kbd></button>
      <button role="menuitem">{ic("copy","ui-icon ui-icon--sm")} Tạo bản sao <kbd>Ctrl D</kbd></button>
      <hr><button role="menuitem" class="is-danger" data-ui-open="confirm">{ic("trash","ui-icon ui-icon--sm")} Xoá…</button>
    </div>
    <div id="ctx-menu" class="ui-menu" popover role="menu" aria-label="Thao tác nhanh">
      <button role="menuitem">Mở</button><button role="menuitem">Chia sẻ…</button><button role="menuitem">Tải xuống</button><hr><button role="menuitem" class="is-danger">Chuyển vào thùng rác</button>
    </div>
  </section>

  <section aria-labelledby="h-ovl">
    <h2 id="h-ovl">Lớp phủ: dialog, bottom sheet, drawer, lightbox</h2>
    <p class="lede">Dùng <code>&lt;dialog&gt;.showModal()</code>: nền tự inert, Esc đóng, focus tự trả về nút mở. Kit không cho mở overlay chồng lên overlay.</p>
    <div class="row">
      <button class="ui-btn ui-btn--danger" data-ui-open="confirm">Xoá dự án…</button>
      <button class="ui-btn" data-ui-open="sheet">Bộ lọc (bottom sheet)</button>
      <button class="ui-btn" data-ui-open="drawer">{ic("cart","ui-icon ui-icon--sm")} Giỏ hàng (drawer)</button>
    </div>
    <div class="ui-gallery" data-ui-lightbox="lb" style="margin-top:var(--space-6)" aria-label="Thư viện ảnh">{gallery}</div>
  </section>

  <section id="pricing" aria-labelledby="h-pop">
    <h2 id="h-pop">Popup có kỷ luật</h2>
    <p class="lede">Popup thu email chỉ mở khi bấm teaser (tab cạnh trái màn hình). Slide-in tự hiện khi đọc tới 60% trang. Mỗi phiên chỉ một popup tự bật, đóng thì im lặng 1 ngày.</p>
    <div class="row">
      <button class="ui-btn ui-btn--outline" onclick="UIKit.toast('Đã lưu thay đổi')">Hiện toast</button>
      <button class="ui-btn ui-btn--outline" onclick="UIKit.toast('Đã xoá 3 ảnh',{{action:'Hoàn tác',onAction:function(){{UIKit.toast('Đã khôi phục 3 ảnh')}}}})">Toast có Hoàn tác</button>
      <button class="ui-btn ui-btn--outline" data-ui-cookie-settings>Cài đặt cookie</button>
      <button class="ui-btn ui-btn--outline" onclick="localStorage.clear();sessionStorage.clear();location.reload()">Đặt lại bộ nhớ popup</button>
      <button class="ui-btn ui-btn--outline" data-ui-coach="coach-1">Tính năng mới</button>
    </div>
  </section>

  <section aria-labelledby="h-step">
    <h2 id="h-step">Thanh bước</h2>
    <ol class="ui-stepper" aria-label="Tiến độ đặt lịch khám">
      <li data-state="complete">Chọn chuyên khoa</li><li data-state="complete">Chọn bác sĩ</li><li aria-current="step">Chọn giờ</li><li>Xác nhận</li>
    </ol>
    <p class="ui-stepper-compact">Bước 3/4 · Chọn giờ</p>
  </section>

  <section aria-labelledby="h-ba">
    <h2 id="h-ba">So sánh trước/sau</h2>
    <div class="ui-ba" style="max-width:560px">
      <div class="ui-ba__img">{art(3,"Phòng khách trước khi cải tạo")}</div>
      <div class="ui-ba__img ui-ba__after">{art(0,"Phòng khách sau khi cải tạo")}</div>
      <span class="ui-ba__label" style="left:var(--space-3)">Trước</span><span class="ui-ba__label" style="right:var(--space-3)">Sau</span>
      <input type="range" min="0" max="100" value="50" aria-label="Kéo để so sánh trước và sau">
      <span class="ui-ba__handle" aria-hidden="true"></span>
    </div>
  </section>

  <section id="book" aria-labelledby="h-cta">
    <h2 id="h-cta">Thanh hành động dính đáy (phone)</h2>
    <p class="lede">Trên màn hình hẹp, khi nút “Đặt bàn” gốc dưới đây cuộn khỏi màn hình, thanh dính đáy hiện ra.</p>
    <a id="book-cta" class="ui-btn ui-btn--primary ui-btn--lg" href="#book">Đặt bàn tối nay</a>
  </section>
</main>

<footer class="ui-footer">
  <div class="ui-container">
    <div class="ui-footer__grid">
      <div><a class="ui-nav__logo" href="#">Gỗ Mộc</a><p class="lede" style="margin-top:var(--space-3)">Nội thất gỗ thật, làm tại Bình Dương. Giao lắp miễn phí nội thành TP.HCM.</p>
        <form class="inline" onsubmit="event.preventDefault();UIKit.toast('Đã đăng ký nhận tin')"><label class="ui-sr-only" for="nl">Email</label><span class="field"><input id="nl" type="email" required placeholder="ban@email.com" autocomplete="email"></span><button class="ui-btn ui-btn--primary">Nhận tin</button></form>
        <p class="lede" style="margin-top:var(--space-2);font-size:var(--font-size-sm)">Một email mỗi tháng về mẫu mới. Huỷ bất cứ lúc nào.</p></div>
      <div><h3>Mua sắm</h3><ul><li><a href="#">Phòng khách</a></li><li><a href="#">Phòng ngủ</a></li><li><a href="#">Bếp &amp; ăn</a></li><li><a href="#">Ưu đãi</a></li></ul></div>
      <div><h3>Hỗ trợ</h3><ul><li><a href="#">Giao hàng &amp; lắp đặt</a></li><li><a href="#">Đổi trả 30 ngày</a></li><li><a href="#">Bảo hành</a></li><li><a href="tel:19001234">1900 1234</a></li></ul></div>
      <div><h3>Công ty</h3><ul><li><a href="#">Câu chuyện</a></li><li><a href="#">Tuyển dụng</a></li><li><a href="#">Phòng mẫu</a></li></ul></div>
      <div><h3>Phòng mẫu Q.3</h3><dl class="ui-hours"><dt>T2–T6</dt><dd>9:00–21:00</dd><dt class="is-today">Hôm nay</dt><dd class="is-today">9:00–21:00</dd><dt>CN</dt><dd>10:00–18:00</dd></dl></div>
    </div>
    <p class="ui-footer__brand" aria-hidden="true">Gỗ Mộc</p>
    <div class="ui-footer__legal"><span>© 2026 Công ty TNHH Gỗ Mộc (tên giả định cho ví dụ) · MST 0300000000</span>
      <span><a href="#">Điều khoản</a> · <a href="#">Quyền riêng tư</a> · <a href="#" data-ui-cookie-settings>Cài đặt cookie</a></span></div>
  </div>
</footer>

<!-- Overlays -->
<dialog class="ui-dialog" id="confirm" aria-labelledby="confirm-h" data-back-closes>
  <form method="dialog">
    <div class="ui-dialog__body"><h2 id="confirm-h">Xoá dự án “Nhà phố Thủ Đức”?</h2><p class="lede" style="margin:0">32 bản vẽ và 4 thành viên sẽ mất quyền truy cập. Không thể hoàn tác.</p></div>
    <div class="ui-dialog__actions"><button class="ui-btn" value="cancel" autofocus>Huỷ</button><button class="ui-btn ui-btn--danger" value="ok" onclick="UIKit.toast('Đã xoá dự án')">Xoá vĩnh viễn</button></div>
  </form>
</dialog>
<dialog class="ui-dialog ui-dialog--sheet" id="sheet" aria-labelledby="sheet-h" data-light-dismiss data-back-closes>
  <div class="ui-dialog__body"><h2 id="sheet-h">Lọc nhà hàng</h2>
    <div class="ui-chips" role="group" aria-label="Khoảng giá"><button class="ui-chip" aria-pressed="false">Dưới 200k</button><button class="ui-chip" aria-pressed="true">200–500k</button><button class="ui-chip" aria-pressed="false">Trên 500k</button></div>
    <div class="ui-chips" role="group" aria-label="Tiện ích"><button class="ui-chip" aria-pressed="false">Có chỗ đậu xe</button><button class="ui-chip" aria-pressed="false">Phòng riêng</button><button class="ui-chip" aria-pressed="false">Mở tới khuya</button></div>
  </div>
  <div class="ui-dialog__actions"><button class="ui-btn ui-btn--ghost" data-ui-close>Xoá lọc</button><button class="ui-btn ui-btn--primary" data-ui-close>Xem 48 quán</button></div>
</dialog>
<dialog class="ui-dialog ui-dialog--drawer" id="drawer" aria-labelledby="drawer-h" data-light-dismiss data-back-closes>
  <div class="ui-dialog__body"><div class="row" style="justify-content:space-between"><h2 id="drawer-h">Giỏ hàng (2)</h2><button class="ui-btn ui-btn--ghost ui-btn--icon" data-ui-close aria-label="Đóng giỏ hàng">{ic("close")}</button></div>
    <div class="file"><span style="width:64px">{art(2,"Bàn trà gỗ sồi")}</span><span style="flex:1">Bàn trà gỗ sồi<small>80 × 50 cm · SL 1</small></span><strong>3.490.000 ₫</strong></div>
    <div class="file"><span style="width:64px">{art(4,"Đèn sàn mây")}</span><span style="flex:1">Đèn sàn mây<small>Cao 150 cm · SL 1</small></span><strong>1.250.000 ₫</strong></div>
    <p class="row" style="justify-content:space-between"><span>Tạm tính</span><strong>4.740.000 ₫</strong></p>
    <p class="lede" style="margin:0;font-size:var(--font-size-sm)">Phí giao hàng và lắp đặt: miễn phí nội thành TP.HCM.</p>
    <button class="ui-btn ui-btn--primary ui-btn--lg">Thanh toán</button></div>
</dialog>
<dialog class="ui-dialog ui-lightbox" id="lb" aria-label="Xem ảnh" data-back-closes>
  <div class="ui-lightbox__stage">
    <div class="ui-lightbox__top"><span data-count></span><button class="ui-btn ui-btn--icon" data-ui-close aria-label="Đóng">{ic("close")}</button></div>
    <div class="ui-lightbox__img"></div>
    <div class="ui-lightbox__nav"><button class="ui-btn" data-prev>{ic("chevron-left")} Trước</button><span data-caption style="align-self:center"></span><button class="ui-btn" data-next>Sau {ic("chevron-right")}</button></div>
  </div>
</dialog>

<button class="ui-teaser" data-ui-teaser="lead" hidden>{ic("gift","ui-icon ui-icon--sm")} Giảm 10% đơn đầu</button>
<dialog class="ui-dialog ui-lead" id="lead" aria-labelledby="lead-h" data-ui-popup data-trigger="teaser" data-remember-days="7">
  <div class="ui-lead__art">{art(1,"")}</div>
  <div class="ui-dialog__body" data-ui-steps>
    <button class="ui-btn ui-btn--ghost ui-btn--icon ui-dialog__close" data-ui-dismiss aria-label="Đóng">{ic("close")}</button>
    <div class="ui-lead__step"><h2 id="lead-h">Bạn đang tìm đồ cho phòng nào?</h2><p class="lede" style="margin:0">Chúng tôi gửi đúng mẫu bạn quan tâm, kèm mã giảm 10% cho đơn đầu.</p>
      <div class="ui-chips"><button class="ui-chip" aria-pressed="false">Phòng khách</button><button class="ui-chip" aria-pressed="false">Phòng ngủ</button><button class="ui-chip" aria-pressed="false">Bếp</button></div>
      <button class="ui-btn ui-btn--primary" data-next-step>Tiếp tục</button></div>
    <div class="ui-lead__step" hidden><form data-lead class="ui-dialog__body" style="padding:0">
      <h2>Nhận mã giảm 10%</h2><label class="field">Email<input type="email" required autocomplete="email"></label>
      <label class="chk"><input type="checkbox"> Tôi đồng ý nhận email về sản phẩm mới. Xem <a href="#">chính sách quyền riêng tư</a>.</label>
      <button class="ui-btn ui-btn--primary">Gửi mã cho tôi</button><button type="button" class="ui-btn ui-btn--ghost" data-ui-dismiss>Không, cảm ơn</button></form></div>
    <div class="ui-lead__step" hidden><h2>Mã của bạn</h2><div class="ui-code"><span id="code">GOMOC10</span><button class="ui-btn ui-btn--sm" data-ui-copy="code">{ic("copy","ui-icon ui-icon--sm")} Sao chép</button></div>
      <p class="lede" style="margin:0">Dùng cho đơn đầu tiên tới hết 31/12/2026.</p><button class="ui-btn" data-ui-dismiss>Tiếp tục mua sắm</button></div>
  </div>
</dialog>
<aside class="ui-slidein" id="slide" popover="manual" data-ui-popup data-trigger="scroll:60" aria-labelledby="slide-h">
  <button class="ui-btn ui-btn--ghost ui-btn--icon ui-dialog__close" data-ui-dismiss aria-label="Đóng gợi ý">{ic("close","ui-icon ui-icon--sm")}</button>
  <h3 id="slide-h">Đọc tiếp: Chọn gỗ cho nhà nồm ẩm</h3><p class="lede" style="margin:0;font-size:var(--font-size-sm)">Gỗ nào ít cong vênh khi độ ẩm trên 80%? 6 phút đọc.</p>
  <a class="ui-btn ui-btn--outline ui-btn--sm ui-btn--arrow" href="#">Đọc bài {ic("arrow-right","ui-icon ui-icon--sm")}</a>
</aside>
<div class="ui-cookie" data-ui-cookie role="region" aria-label="Cài đặt cookie" hidden>
  <p>Chúng tôi dùng cookie thiết yếu để trang hoạt động. Bạn có muốn bật thêm cookie phân tích để chúng tôi biết trang nào cần cải thiện? <a href="#">Chính sách cookie</a></p>
  <div class="ui-cookie__actions"><button class="ui-btn ui-btn--outline" data-consent="reject">Từ chối cookie phân tích</button><button class="ui-btn ui-btn--outline" data-consent="accept">Chấp nhận cookie phân tích</button></div>
</div>
<div class="ui-coach" id="coach-1" popover role="dialog" aria-label="Tính năng mới">
  <p><strong>Mới:</strong> lưu bộ lọc yêu thích để dùng lại chỉ với một chạm.</p>
  <footer><span>1/1</span><button class="ui-btn ui-btn--sm" popovertarget="coach-1" popovertargetaction="hide">Đã hiểu</button></footer>
</div>
<div class="ui-cta-bar" data-ui-cta-bar="#book-cta"><span class="ui-cta-bar__price">Bếp Nhà Sen</span><a class="ui-btn ui-btn--primary" href="#book">Đặt bàn</a></div>
<a class="ui-btn ui-btn--icon ui-btn--outline ui-top" href="#main" aria-label="Lên đầu trang">{ic("arrow-up")}</a>

<script src="../../skill/kit/kit.js"></script>
<script>
  UIKit.init();
  var p = document.getElementById('preset'), t = document.getElementById('theme'), q = new URLSearchParams(location.search);
  function apply() {{ document.getElementById('tokens').href = '../../tokens/exports/' + p.value + '/tokens.css';
    if (t.value) document.documentElement.setAttribute('data-theme', t.value); else document.documentElement.removeAttribute('data-theme'); }}
  if (q.get('preset')) p.value = q.get('preset'); if (q.get('theme')) t.value = q.get('theme');
  p.onchange = t.onchange = apply; apply();
</script>
</body>
</html>
'''
(H / "index.html").write_text(html, encoding="utf-8")
print("ok", len(html))
