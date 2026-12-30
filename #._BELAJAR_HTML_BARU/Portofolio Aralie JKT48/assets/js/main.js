/* =========================================================
   ARALIE JKT48 — PORTFOLIO (interactions)
   Author: Habib Muzakki Piliang
   - Theme engine: Auto (device) / Dark / Light
   - Reveal on scroll, navbar, mobile menu, scroll-to-top
   ========================================================= */
(function () {
  "use strict";

  var root = document.documentElement;
  var STORAGE_KEY = "aralie-theme";

  /* ---------- THEME ENGINE (3 mode) ---------- */
  function applyTheme(mode) {
    // mode: "auto" | "dark" | "light"
    root.setAttribute("data-theme", mode);
    // keep Bootstrap 5 color modes in sync
    var bsTheme = mode === "auto"
      ? (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light")
      : mode;
    root.setAttribute("data-bs-theme", bsTheme);

    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute("content", bsTheme === "dark" ? "#0b0910" : "#fbf7f3");

    document.querySelectorAll("[data-theme-btn]").forEach(function (btn) {
      btn.setAttribute("aria-pressed", btn.getAttribute("data-theme-btn") === mode ? "true" : "false");
    });
    try { localStorage.setItem(STORAGE_KEY, mode); } catch (e) {}
  }

  function initTheme() {
    var saved = "auto";
    try { saved = localStorage.getItem(STORAGE_KEY) || "auto"; } catch (e) {}
    if (["auto", "dark", "light"].indexOf(saved) === -1) saved = "auto";
    applyTheme(saved);

    document.querySelectorAll("[data-theme-btn]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        applyTheme(btn.getAttribute("data-theme-btn"));
      });
    });

    // React to device theme change while in "auto"
    window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", function () {
      if (root.getAttribute("data-theme") === "auto") applyTheme("auto");
    });
  }

  /* ---------- NAVBAR + MENU + TO-TOP ---------- */
  function initNav() {
    var nav = document.querySelector(".site-nav");
    var toTop = document.querySelector(".to-top");
    var toggle = document.getElementById("navToggle");
    var links = document.getElementById("navLinks");

    // Section highlight helpers (declared before first use)
    var sections = Array.prototype.slice.call(document.querySelectorAll("section[id]"));
    var navAnchors = Array.prototype.slice.call(document.querySelectorAll(".nav-links a[href^='#']"));
    function updateActive() {
      var pos = (window.scrollY || window.pageYOffset) + 120;
      var current = "";
      sections.forEach(function (s) { if (s.offsetTop <= pos) current = s.id; });
      navAnchors.forEach(function (a) {
        a.classList.toggle("active", a.getAttribute("href") === "#" + current);
      });
    }

    function onScroll() {
      var y = window.scrollY || window.pageYOffset;
      if (nav) nav.classList.toggle("scrolled", y > 12);
      if (toTop) toTop.classList.toggle("show", y > 520);
      updateActive();
    }
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();

    if (toggle && links) {
      toggle.addEventListener("click", function () {
        links.classList.toggle("open");
        toggle.setAttribute("aria-expanded", links.classList.contains("open") ? "true" : "false");
      });
      links.querySelectorAll("a").forEach(function (a) {
        a.addEventListener("click", function () { links.classList.remove("open"); });
      });
    }

    if (toTop) toTop.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }

  /* ---------- REVEAL ON SCROLL ---------- */
  function initReveal() {
    var els = document.querySelectorAll(".reveal");
    if (!("IntersectionObserver" in window)) {
      els.forEach(function (el) { el.classList.add("in"); });
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -60px 0px" });
    els.forEach(function (el) { io.observe(el); });
  }

  /* ---------- YEAR ---------- */
  function initYear() {
    var y = document.getElementById("year");
    if (y) y.textContent = new Date().getFullYear();
  }

  document.addEventListener("DOMContentLoaded", function () {
    initTheme();
    initNav();
    initReveal();
    initYear();
  });
})();
