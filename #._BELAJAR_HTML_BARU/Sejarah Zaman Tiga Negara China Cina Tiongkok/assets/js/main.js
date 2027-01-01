/* ============================================================
   SAMKOK — main.js
   Tema Otomatis / Gelap / Terang + interaksi UI
   CSS3 murni + Bootstrap 5 (tanpa library tambahan)
   ============================================================ */
(function () {
  "use strict";

  /* --------------------------------------------------------
     1. TEMA: otomatis (ikut perangkat), gelap, terang
     -------------------------------------------------------- */
  var STORE_KEY = "samkok-theme";
  var root = document.documentElement;
  var mq = window.matchMedia("(prefers-color-scheme: dark)");

  function resolve(mode) {
    if (mode === "auto") return mq.matches ? "dark" : "light";
    return mode;
  }

  function applyTheme(mode) {
    var resolved = resolve(mode);
    root.setAttribute("data-bs-theme", resolved);   // Bootstrap 5.3
    root.setAttribute("data-theme-mode", mode);      // status tombol

    document.querySelectorAll("[data-theme-btn]").forEach(function (btn) {
      var on = btn.getAttribute("data-theme-btn") === mode;
      btn.setAttribute("aria-pressed", on ? "true" : "false");
      btn.setAttribute("title", on ? "Tema aktif" : "Ganti ke tema ini");
    });

    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute("content", resolved === "dark" ? "#0c0d10" : "#f6f2ea");
  }

  function savedTheme() {
    try { return localStorage.getItem(STORE_KEY) || "auto"; }
    catch (e) { return "auto"; }
  }

  var currentMode = savedTheme();
  applyTheme(currentMode);

  document.addEventListener("click", function (e) {
    var btn = e.target.closest("[data-theme-btn]");
    if (!btn) return;
    currentMode = btn.getAttribute("data-theme-btn");
    try { localStorage.setItem(STORE_KEY, currentMode); } catch (err) {}
    applyTheme(currentMode);
  });

  // Ikut berubah kalau pengaturan perangkat berubah (mode otomatis)
  var onSystemChange = function () { if (currentMode === "auto") applyTheme("auto"); };
  if (mq.addEventListener) mq.addEventListener("change", onSystemChange);
  else if (mq.addListener) mq.addListener(onSystemChange);

  /* --------------------------------------------------------
     2. NAVBAR: bayangan saat di-scroll + tautan aktif
     -------------------------------------------------------- */
  var nav = document.querySelector(".site-nav");
  var bar = document.querySelector(".read-progress");
  var toTop = document.querySelector(".to-top");

  function onScroll() {
    var y = window.scrollY || document.documentElement.scrollTop;

    if (nav) nav.classList.toggle("is-scrolled", y > 12);

    if (bar) {
      var h = document.documentElement.scrollHeight - window.innerHeight;
      bar.style.width = (h > 0 ? (y / h) * 100 : 0) + "%";
    }
    if (toTop) toTop.classList.toggle("show", y > 520);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  if (toTop) {
    toTop.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }

  // Tandai menu yang sedang dibuka
  var path = (location.pathname.split("/").pop() || "index.html").toLowerCase();
  document.querySelectorAll(".site-nav .nav-link").forEach(function (link) {
    var href = (link.getAttribute("href") || "").toLowerCase();
    if (href === path || (path === "" && href === "index.html")) {
      link.classList.add("active");
      link.setAttribute("aria-current", "page");
    }
  });

  /* --------------------------------------------------------
     3. ANIMASI MUNCUL SAAT DI-SCROLL
     -------------------------------------------------------- */
  var reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && reveals.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -60px 0px" });
    reveals.forEach(function (el, i) {
      el.style.transitionDelay = (i % 4) * 70 + "ms";
      io.observe(el);
    });
  } else {
    reveals.forEach(function (el) { el.classList.add("in"); });
  }

  /* --------------------------------------------------------
     4. FILTER TOKOH (Wei / Shu / Wu / Jin / Lainnya)
     -------------------------------------------------------- */
  var filterBtns = document.querySelectorAll("[data-filter]");
  var charCards = document.querySelectorAll("[data-faction]");
  var counter = document.getElementById("charCount");

  function updateCharCount() {
    if (!counter) return;
    var n = 0;
    charCards.forEach(function (card) {
      if (card.style.display !== "none") n++;
    });
    counter.textContent = n;
  }

  if (filterBtns.length) {
    updateCharCount();
    filterBtns.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var key = btn.getAttribute("data-filter");
        filterBtns.forEach(function (b) {
          b.classList.toggle("is-active", b === btn);
          b.setAttribute("aria-pressed", b === btn ? "true" : "false");
        });
        charCards.forEach(function (card) {
          var show = key === "all" || card.getAttribute("data-faction") === key;
          card.style.display = show ? "" : "none";
        });
        updateCharCount();
      });
    });
  }

  /* --------------------------------------------------------
     5. TAHUN DI FOOTER
     -------------------------------------------------------- */
  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });
})();
