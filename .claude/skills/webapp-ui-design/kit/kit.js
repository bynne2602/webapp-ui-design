/* webapp-ui-design kit.js — hành vi cho kit.css. Không phụ thuộc thư viện. MIT.
   Gọi UIKit.init(root?) sau khi DOM sẵn sàng. Mỗi phần tự bỏ qua nếu không có markup tương ứng.
   Nguyên tắc: dùng <dialog>/popover gốc (không tự viết focus trap), tôn trọng prefers-reduced-motion, nhớ lựa chọn người dùng. */
(function (w, d) {
  "use strict";
  var reduce = w.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var store = {
    get: function (k) { try { return JSON.parse(localStorage.getItem("ui:" + k)); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem("ui:" + k, JSON.stringify(v)); } catch (e) {} }
  };
  var sess = { get: function (k) { try { return sessionStorage.getItem("ui:" + k); } catch (e) { return null; } }, set: function (k) { try { sessionStorage.setItem("ui:" + k, "1"); } catch (e) {} } };
  function $$(sel, root) { return Array.prototype.slice.call((root || d).querySelectorAll(sel)); }
  function days(n) { return Date.now() + n * 864e5; }

  /* Header dính: thêm "scrolled"; phone ẩn khi cuộn xuống, hiện khi cuộn lên (NN/g: partially persistent). */
  function header(root) {
    $$(".ui-header", root).forEach(function (h) {
      d.documentElement.style.setProperty("--ui-header-h", h.offsetHeight + "px");
      var last = w.scrollY, ticking = false, hideOnScroll = h.hasAttribute("data-headroom");
      function update() {
        var y = w.scrollY, st = [];
        if (y > 8) st.push("scrolled");
        var menuOpen = h.querySelector('[aria-expanded="true"]');
        if (hideOnScroll && !reduce && !menuOpen && y > h.offsetHeight * 2) {
          if (y > last + 8) st.push("hidden"); else if (y > last - 6 && /hidden/.test(h.dataset.state || "")) st.push("hidden");
        }
        h.dataset.state = st.join(" "); last = y; ticking = false;
      }
      w.addEventListener("scroll", function () { if (!ticking) { ticking = true; w.requestAnimationFrame(update); } }, { passive: true });
      h.addEventListener("focusin", function () { h.dataset.state = (h.dataset.state || "").replace("hidden", ""); });
      update();
    });
  }

  /* Menu mobile toàn màn */
  function mobileMenu(root) {
    $$("[data-ui-menu-toggle]", root).forEach(function (btn) {
      var panel = d.getElementById(btn.getAttribute("aria-controls"));
      if (!panel) return;
      function set(open) {
        btn.setAttribute("aria-expanded", String(open)); panel.hidden = !open;
        d.documentElement.style.overflow = open ? "hidden" : "";
        if (open) { var f = panel.querySelector("a,button"); f && f.focus(); } else btn.focus();
      }
      btn.addEventListener("click", function () { set(btn.getAttribute("aria-expanded") !== "true"); });
      panel.addEventListener("keydown", function (e) { if (e.key === "Escape") set(false); });
      $$("[data-ui-menu-close]", panel).forEach(function (c) { c.addEventListener("click", function () { set(false); }); });
    });
  }

  /* Mega menu: click/Enter mở ngay; hover mở sau 500ms, đóng sau 500ms khi rời cả trigger lẫn panel (NN/g). */
  function mega(root) {
    $$("[data-ui-mega]", root).forEach(function (btn) {
      var panel = d.getElementById(btn.getAttribute("aria-controls")), li = btn.closest("li") || btn.parentNode, tOpen, tClose;
      if (!panel) return;
      var finePointer = w.matchMedia("(hover: hover) and (pointer: fine)").matches;
      function set(open) {
        clearTimeout(tOpen); clearTimeout(tClose);
        $$("[data-ui-mega][aria-expanded='true']").forEach(function (o) { if (o !== btn) { o.setAttribute("aria-expanded", "false"); var p = d.getElementById(o.getAttribute("aria-controls")); p && (p.hidden = true); } });
        btn.setAttribute("aria-expanded", String(open)); panel.hidden = !open;
      }
      btn.addEventListener("click", function () { set(btn.getAttribute("aria-expanded") !== "true"); });
      if (finePointer) {
        [li, panel].forEach(function (el) {
          el.addEventListener("mouseenter", function () { clearTimeout(tClose); if (btn.getAttribute("aria-expanded") !== "true") tOpen = setTimeout(function () { set(true); }, 500); });
          el.addEventListener("mouseleave", function () { clearTimeout(tOpen); tClose = setTimeout(function () { set(false); }, 500); });
        });
      }
      d.addEventListener("keydown", function (e) { if (e.key === "Escape" && btn.getAttribute("aria-expanded") === "true") { set(false); btn.focus(); } });
      d.addEventListener("click", function (e) { if (!li.contains(e.target) && !panel.contains(e.target)) { if (btn.getAttribute("aria-expanded") === "true") set(false); } });
    });
  }

  /* Menu (role=menu) — bàn phím ↑↓ Home End, Esc; dùng popover gốc nếu có. Context menu: chuột phải / Shift+F10. */
  function menus(root) {
    function wire(menu, trigger) {
      var items = function () { return $$('[role="menuitem"]:not([aria-disabled="true"])', menu); };
      menu.addEventListener("keydown", function (e) {
        var it = items(), i = it.indexOf(d.activeElement);
        if (e.key === "ArrowDown") { e.preventDefault(); it[(i + 1) % it.length].focus(); }
        else if (e.key === "ArrowUp") { e.preventDefault(); it[(i - 1 + it.length) % it.length].focus(); }
        else if (e.key === "Home") { e.preventDefault(); it[0].focus(); }
        else if (e.key === "End") { e.preventDefault(); it[it.length - 1].focus(); }
      });
      menu.addEventListener("toggle", function (e) {
        if (trigger) trigger.setAttribute("aria-expanded", String(e.newState === "open"));
        if (e.newState === "open") { var f = items()[0]; f && f.focus(); } else if (trigger && menu.contains(d.activeElement)) trigger.focus();
      });
      items().forEach(function (it) { it.addEventListener("click", function () { menu.hidePopover && menu.hidePopover(); }); });
    }
    $$("[data-ui-menu]", root).forEach(function (btn) {
      var menu = d.getElementById(btn.getAttribute("popovertarget") || btn.getAttribute("aria-controls"));
      if (!menu) return; wire(menu, btn);
      menu.addEventListener("toggle", function (e) { if (e.newState === "open") place(menu, btn.getBoundingClientRect()); });
    });
    $$("[data-ui-contextmenu]", root).forEach(function (area) {
      var menu = d.getElementById(area.getAttribute("data-ui-contextmenu")); if (!menu) return; wire(menu, null);
      function open(x, y) { menu.showPopover(); place(menu, { left: x, right: x, top: y, bottom: y }); }
      area.addEventListener("contextmenu", function (e) { e.preventDefault(); open(e.clientX, e.clientY); });
      area.addEventListener("keydown", function (e) { if ((e.shiftKey && e.key === "F10") || e.key === "ContextMenu") { e.preventDefault(); var r = area.getBoundingClientRect(); open(r.left + 16, r.top + 16); } });
    });
  }
  function place(el, r) {
    var vw = w.innerWidth, vh = w.innerHeight, ew = el.offsetWidth, eh = el.offsetHeight, pad = 8;
    var left = Math.min(Math.max(pad, r.left), vw - ew - pad), top = r.bottom + 4;
    if (top + eh > vh - pad) top = Math.max(pad, r.top - eh - 4);
    el.style.left = left + "px"; el.style.top = top + "px";
  }

  /* Dialog: <button data-ui-open="id">; đóng bằng [data-ui-close] hoặc form[method=dialog]; Back của trình duyệt đóng dialog. */
  function dialogs(root) {
    $$("[data-ui-open]", root).forEach(function (btn) {
      btn.addEventListener("click", function () { open(d.getElementById(btn.getAttribute("data-ui-open"))); });
    });
    $$("dialog.ui-dialog", root).forEach(function (dlg) {
      $$("[data-ui-close]", dlg).forEach(function (c) { c.addEventListener("click", function () { dlg.close(); }); });
      if (dlg.hasAttribute("data-light-dismiss")) dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
      dlg.addEventListener("close", function () { if (history.state && history.state.uiDialog === dlg.id) history.back(); });
    });
    w.addEventListener("popstate", function () { $$("dialog.ui-dialog[open]").forEach(function (x) { x.close(); }); });
  }
  function open(dlg) {
    if (!dlg || dlg.open) return;
    if ($$("dialog.ui-dialog[open]").length) return; // không chồng overlay (NN/g)
    dlg.showModal();
    if (dlg.hasAttribute("data-back-closes")) history.pushState({ uiDialog: dlg.id }, "");
  }

  /* Lightbox: [data-ui-lightbox] chứa các button > img|svg; ←/→ chuyển, Esc đóng (dialog), Back đóng. */
  function lightbox(root) {
    $$("[data-ui-lightbox]", root).forEach(function (gal) {
      var dlg = d.getElementById(gal.getAttribute("data-ui-lightbox")); if (!dlg) return;
      var items = $$("button", gal), idx = 0, stage = dlg.querySelector(".ui-lightbox__img"), count = dlg.querySelector("[data-count]"), cap = dlg.querySelector("[data-caption]");
      function show(i) {
        idx = (i + items.length) % items.length; var src = items[idx].firstElementChild.cloneNode(true);
        stage.replaceChildren(src); count && (count.textContent = (idx + 1) + " / " + items.length);
        cap && (cap.textContent = items[idx].getAttribute("aria-label") || "");
        dlg.setAttribute("aria-label", "Ảnh " + (idx + 1) + " trên " + items.length);
      }
      items.forEach(function (b, i) { b.addEventListener("click", function () { show(i); open(dlg); }); });
      dlg.querySelector("[data-prev]").addEventListener("click", function () { show(idx - 1); });
      dlg.querySelector("[data-next]").addEventListener("click", function () { show(idx + 1); });
      dlg.addEventListener("keydown", function (e) { if (e.key === "ArrowLeft") show(idx - 1); if (e.key === "ArrowRight") show(idx + 1); });
      var x0 = null;
      stage.addEventListener("pointerdown", function (e) { x0 = e.clientX; });
      stage.addEventListener("pointerup", function (e) { if (x0 !== null && Math.abs(e.clientX - x0) > 40) show(idx + (e.clientX < x0 ? 1 : -1)); x0 = null; });
    });
  }

  /* Popup marketing có kỷ luật: 1 lần/phiên, nhớ "đã đóng" N ngày, không bao giờ trên trang có data-no-popup.
     data-trigger: "teaser" (chỉ khi bấm), "scroll:50", "time:12", "exit" (desktop, mouseout lên mép trên). */
  function popups(root) {
    if (d.body.hasAttribute("data-no-popup")) return;
    $$("[data-ui-popup]", root).forEach(function (el) {
      var id = el.id, key = "popup:" + id, quiet = store.get(key);
      if (quiet && quiet > Date.now()) return;
      var trig = el.getAttribute("data-trigger") || "teaser", fired = false;
      var remember = parseInt(el.getAttribute("data-remember-days") || "1", 10);
      function show() {
        if (fired || sess.get("popup-shown")) return; fired = true; sess.set("popup-shown");
        if (el.tagName === "DIALOG") open(el); else if (el.showPopover) el.showPopover(); else el.hidden = false;
      }
      function dismiss() { store.set(key, days(remember)); }
      el.addEventListener("close", dismiss); el.addEventListener("toggle", function (e) { if (e.newState === "closed") dismiss(); });
      $$("[data-ui-dismiss]", el).forEach(function (b) { b.addEventListener("click", function () { el.close ? el.close() : el.hidePopover(); }); });
      var m = /^(\w+)(?::(\d+))?$/.exec(trig) || [];
      if (m[1] === "scroll") {
        var pct = +m[2] || 50;
        w.addEventListener("scroll", function onS() { var p = (w.scrollY + w.innerHeight) / d.documentElement.scrollHeight * 100; if (p >= pct) { w.removeEventListener("scroll", onS); show(); } }, { passive: true });
      } else if (m[1] === "time") { setTimeout(show, (+m[2] || 12) * 1000); }
      else if (m[1] === "exit" && w.matchMedia("(pointer: fine)").matches) {
        var armed = false; setTimeout(function () { armed = true; }, 10000);
        d.addEventListener("mouseout", function (e) { if (armed && !e.relatedTarget && e.clientY <= 0) show(); });
      }
      $$('[data-ui-teaser="' + id + '"]').forEach(function (t) { t.hidden = false; t.addEventListener("click", function () { fired = false; sess.set("x"); if (el.tagName === "DIALOG") open(el); else el.showPopover(); }); });
    });
    // nhiều bước trong popup thu email
    $$("[data-ui-steps]", root).forEach(function (wrap) {
      var steps = $$(".ui-lead__step", wrap);
      $$("[data-next-step]", wrap).forEach(function (b) { b.addEventListener("click", function () { var i = steps.findIndex(function (s) { return !s.hidden; }); steps[i].hidden = true; steps[i + 1].hidden = false; var f = steps[i + 1].querySelector("input,button"); f && f.focus(); }); });
      var form = wrap.querySelector("form[data-lead]");
      form && form.addEventListener("submit", function (e) { e.preventDefault(); var i = steps.findIndex(function (s) { return !s.hidden; }); steps[i].hidden = true; steps[steps.length - 1].hidden = false; });
    });
    $$("[data-ui-copy]", root).forEach(function (b) {
      b.addEventListener("click", function () { var t = d.getElementById(b.getAttribute("data-ui-copy")).textContent.trim(); navigator.clipboard && navigator.clipboard.writeText(t); toast("Đã sao chép mã " + t); });
    });
  }

  /* Cookie consent: Chấp nhận = Từ chối về độ nổi bật; nhớ lựa chọn 180 ngày; [data-ui-cookie-settings] mở lại. */
  function cookie(root) {
    $$("[data-ui-cookie]", root).forEach(function (bar) {
      var v = store.get("cookie");
      bar.hidden = !!v;
      $$("[data-consent]", bar).forEach(function (b) { b.addEventListener("click", function () { store.set("cookie", { v: b.getAttribute("data-consent"), at: Date.now() }); bar.hidden = true; toast(b.getAttribute("data-consent") === "accept" ? "Đã bật cookie phân tích" : "Đã tắt cookie phân tích"); }); });
      $$("[data-ui-cookie-settings]").forEach(function (b) { b.addEventListener("click", function (e) { e.preventDefault(); bar.hidden = false; bar.querySelector("button").focus(); }); });
    });
  }

  /* Toast: role=status (lỗi dùng toast({tone:'error'}) → role=alert); tự ẩn 5s (10s nếu có action), dừng khi hover/focus. */
  var region;
  function toast(msg, opt) {
    opt = opt || {};
    if (!region) { region = d.createElement("div"); region.className = "ui-toasts"; region.setAttribute("aria-live", "polite"); d.body.appendChild(region); }
    var t = d.createElement("div"); t.className = "ui-toast"; t.setAttribute("role", opt.tone === "error" ? "alert" : "status");
    t.appendChild(d.createTextNode(msg));
    if (opt.action) { var b = d.createElement("button"); b.className = "ui-btn ui-btn--sm"; b.textContent = opt.action; b.addEventListener("click", function () { opt.onAction && opt.onAction(); t.remove(); }); t.appendChild(b); }
    region.appendChild(t); while (region.children.length > 3) region.firstChild.remove();
    var ms = opt.action ? 10000 : 5000, timer = setTimeout(function () { t.remove(); }, ms);
    t.addEventListener("mouseenter", function () { clearTimeout(timer); }); t.addEventListener("focusin", function () { clearTimeout(timer); });
    t.addEventListener("mouseleave", function () { timer = setTimeout(function () { t.remove(); }, 2000); });
    return t;
  }

  /* Thanh CTA dính đáy: chỉ hiện khi CTA gốc ra khỏi viewport. Back-to-top sau 2 màn hình. */
  function sticky(root) {
    $$("[data-ui-cta-bar]", root).forEach(function (bar) {
      var src = d.querySelector(bar.getAttribute("data-ui-cta-bar")); if (!src || !("IntersectionObserver" in w)) return;
      new IntersectionObserver(function (en) { bar.dataset.state = en[0].isIntersecting ? "hidden" : "visible"; }).observe(src);
    });
    $$(".ui-top", root).forEach(function (b) {
      w.addEventListener("scroll", function () { b.dataset.state = w.scrollY > w.innerHeight * 2 ? "visible" : "hidden"; }, { passive: true });
    });
  }

  /* Nút magnetic (≤ 6px, chỉ pointer fine, tắt khi reduced motion) */
  function magnetic(root) {
    if (reduce || !w.matchMedia("(pointer: fine)").matches) return;
    $$(".ui-btn--magnetic", root).forEach(function (b) {
      b.addEventListener("pointermove", function (e) { var r = b.getBoundingClientRect(); b.style.setProperty("--mx", ((e.clientX - r.left) / r.width - 0.5) * 12 + "px"); b.style.setProperty("--my", ((e.clientY - r.top) / r.height - 0.5) * 12 + "px"); });
      b.addEventListener("pointerleave", function () { b.style.setProperty("--mx", "0px"); b.style.setProperty("--my", "0px"); });
    });
  }

  /* Before/after: input range điều khiển --pos */
  function beforeAfter(root) {
    $$(".ui-ba", root).forEach(function (ba) { var r = ba.querySelector('input[type="range"]'); r && r.addEventListener("input", function () { ba.style.setProperty("--pos", r.value + "%"); }); });
  }

  /* Chip toggle + coachmark */
  function chips(root) { $$(".ui-chip[aria-pressed]", root).forEach(function (c) { c.addEventListener("click", function () { c.setAttribute("aria-pressed", String(c.getAttribute("aria-pressed") !== "true")); }); }); }
  function coach(root) {
    $$("[data-ui-coach]", root).forEach(function (target) {
      var tip = d.getElementById(target.getAttribute("data-ui-coach")); if (!tip || store.get("coach:" + tip.id)) return;
      target.classList.add("ui-beacon");
      target.addEventListener("click", function () { if (!tip.matches(":popover-open")) { tip.showPopover(); place(tip, target.getBoundingClientRect()); } }, { once: true });
      tip.addEventListener("toggle", function (e) { if (e.newState === "closed") { store.set("coach:" + tip.id, 1); target.classList.remove("ui-beacon"); } });
    });
  }

  /* Theme 3 trạng thái (THM-07): "system" | "light" | "dark", lưu ở localStorage["theme"].
     Markup: <fieldset data-ui-theme> chứa 3 radio value=system|light|dark. Script chặn trong <head> áp theme trước khi vẽ. */
  function applyTheme(v) {
    var html = d.documentElement;
    if (v === "light" || v === "dark") html.setAttribute("data-theme", v); else html.removeAttribute("data-theme");
    try { localStorage.setItem("theme", v === "light" || v === "dark" ? v : "system"); } catch (e) {}
    $$("[data-ui-theme] input[type=radio]").forEach(function (r) { r.checked = r.value === (v || "system"); });
  }
  function theme(root) {
    var cur = null; try { cur = localStorage.getItem("theme"); } catch (e) {}
    $$("[data-ui-theme]", root).forEach(function (g) {
      $$("input[type=radio]", g).forEach(function (r) {
        r.checked = r.value === (cur || "system");
        r.addEventListener("change", function () { if (r.checked) applyTheme(r.value); });
      });
    });
  }

  function init(root) { [header, mobileMenu, mega, menus, dialogs, lightbox, popups, cookie, sticky, magnetic, beforeAfter, chips, coach, theme].forEach(function (f) { try { f(root || d); } catch (e) { console.error("[ui-kit]", f.name, e); } }); }
  w.UIKit = { init: init, toast: toast, open: open, store: store, setTheme: applyTheme };
})(window, document);
