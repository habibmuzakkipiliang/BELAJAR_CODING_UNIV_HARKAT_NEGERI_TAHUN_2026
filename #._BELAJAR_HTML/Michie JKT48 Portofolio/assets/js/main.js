/* ==========================================================================
   Michie JKT48 (Michelle Alexandra) — Portfolio
   Dibuat oleh Habib Muzakki Piliang
   Script : ES6 vanilla (tanpa dependensi) — ringan & cepat
   Fitur  : Tema Otomatis/Gelap/Terang, reveal-animation, lightbox, dll.
   ========================================================================== */
(function () {
  "use strict";

  /* ----------------------------------------------------------------------
     1. TEMA — Otomatis (perangkat) / Gelap / Terang
     ---------------------------------------------------------------------- */
  var STORAGE_KEY = "michie-theme";
  var root = document.documentElement;
  var media = window.matchMedia("(prefers-color-scheme: dark)");
  var themeButtons = Array.prototype.slice.call(document.querySelectorAll("[data-theme-set]"));

  function savedTheme() {
    try { return localStorage.getItem(STORAGE_KEY); } catch (e) { return null; }
  }

  // Tema tersimpan dipakai lebih awal (lihat inline script di <head>) untuk
  // mencegah kedipan. Di sini kita hanya sinkronkan UI + theme-color.
  function currentTheme() {
    return savedTheme() || "auto";
  }

  function resolveIsDark(theme) {
    return theme === "dark" || (theme === "auto" && media.matches);
  }

  function syncUI(theme) {
    themeButtons.forEach(function (btn) {
      var on = btn.getAttribute("data-theme-set") === theme;
      btn.classList.toggle("active", on);
      btn.setAttribute("aria-pressed", on ? "true" : "false");
    });
    var bar = document.querySelector('meta[name="theme-color"]:not([media])');
    if (bar) bar.setAttribute("content", resolveIsDark(theme) ? "#0b0709" : "#fbf7f3");
  }

  function applyTheme(theme) {
    root.setAttribute("data-theme", theme);
    try { localStorage.setItem(STORAGE_KEY, theme); } catch (e) {}
    syncUI(theme);
  }

  themeButtons.forEach(function (btn) {
    btn.addEventListener("click", function () {
      applyTheme(btn.getAttribute("data-theme-set"));
    });
  });

  // Ikut berubah saat perangkat berganti mode (hanya bila memilih "Otomatis")
  var onSchemeChange = function () { if (currentTheme() === "auto") syncUI("auto"); };
  if (media.addEventListener) media.addEventListener("change", onSchemeChange);
  else if (media.addListener) media.addListener(onSchemeChange);

  syncUI(currentTheme());

  /* ----------------------------------------------------------------------
     2. NAVBAR — efek saat menggulir + menu mobile
     ---------------------------------------------------------------------- */
  var nav = document.getElementById("navLux");
  var toTop = document.getElementById("toTop");

  function onScroll() {
    var y = window.scrollY || document.documentElement.scrollTop;
    if (nav) nav.classList.toggle("scrolled", y > 30);
    if (toTop) toTop.classList.toggle("show", y > 600);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // Tutup menu mobile setelah memilih tautan
  var collapseEl = document.getElementById("navMenu");
  if (collapseEl && window.bootstrap) {
    Array.prototype.forEach.call(collapseEl.querySelectorAll(".nav-link"), function (link) {
      link.addEventListener("click", function () {
        var inst = bootstrap.Collapse.getInstance(collapseEl);
        if (inst && collapseEl.classList.contains("show")) inst.hide();
      });
    });
  }

  if (toTop) {
    toTop.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }

  /* ----------------------------------------------------------------------
     3. REVEAL ON SCROLL
     ---------------------------------------------------------------------- */
  var reveals = Array.prototype.slice.call(document.querySelectorAll(".reveal"));
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -8% 0px" });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("is-visible"); });
  }

  /* ----------------------------------------------------------------------
     4. SCROLLSPY — tandai menu aktif
     ---------------------------------------------------------------------- */
  var sections = Array.prototype.slice.call(document.querySelectorAll("section[id]"));
  var navLinks = Array.prototype.slice.call(document.querySelectorAll('.nav-lux .nav-link[href^="#"]'));

  if ("IntersectionObserver" in window && sections.length) {
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          var id = entry.target.getAttribute("id");
          navLinks.forEach(function (l) {
            l.classList.toggle("active", l.getAttribute("href") === "#" + id);
          });
        }
      });
    }, { rootMargin: "-45% 0px -50% 0px", threshold: 0 });
    sections.forEach(function (s) { spy.observe(s); });
  }

  /* ----------------------------------------------------------------------
     5. LIGHTBOX GALERI
     ---------------------------------------------------------------------- */
  var lightbox = document.getElementById("lightbox");
  var lightboxImg = document.getElementById("lightboxImg");

  document.querySelectorAll("[data-lightbox]").forEach(function (item) {
    item.addEventListener("click", function () {
      var src = item.getAttribute("data-lightbox");
      if (!lightbox || !lightboxImg) return;
      lightboxImg.setAttribute("src", src);
      lightboxImg.setAttribute("alt", item.getAttribute("data-caption") || "Foto Michie JKT48");
      lightbox.classList.add("open");
      document.body.style.overflow = "hidden";
    });
  });

  function closeLightbox() {
    if (!lightbox) return;
    lightbox.classList.remove("open");
    document.body.style.overflow = "";
  }
  if (lightbox) {
    lightbox.addEventListener("click", function (e) {
      if (e.target === lightbox || e.target.classList.contains("close")) closeLightbox();
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") closeLightbox();
    });
  }

  /* ----------------------------------------------------------------------
     6. TAHUN FOOTER
     ---------------------------------------------------------------------- */
  var yearEl = document.getElementById("year");
  if (yearEl) yearEl.textContent = String(new Date().getFullYear());
})();
