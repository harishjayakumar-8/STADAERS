/**
 * STADAERS Professional UI — v5.0
 * Smart Traffic Accident Detection And Emergency Response System
 * Unified Frontend JavaScript Module
 */

(function () {
  "use strict";

  /* ============================================================
     PROFESSIONAL TOAST NOTIFICATION SYSTEM
     ============================================================ */
  const ICONS = {
    success: '<i class="bi bi-check-circle-fill"></i>',
    error:   '<i class="bi bi-x-circle-fill"></i>',
    warning: '<i class="bi bi-exclamation-triangle-fill"></i>',
    info:    '<i class="bi bi-info-circle-fill"></i>',
  };

  const TITLES = {
    success: "Success",
    error:   "Error",
    warning: "Warning",
    info:    "Notice",
  };

  function getWrap() {
    let w = document.querySelector(".toast-wrap");
    if (!w) {
      w = document.createElement("div");
      w.className = "toast-wrap";
      document.body.appendChild(w);
    }
    return w;
  }

  function showToast(message, type = "info", duration = 4500) {
    const wrap  = getWrap();
    const toast = document.createElement("div");
    toast.className = `toast ${type}`;

    toast.innerHTML = `
      <div class="toast-icon">${ICONS[type] || ICONS.info}</div>
      <div class="toast-body">
        <div class="toast-title">${TITLES[type] || "Notice"}</div>
        <div class="toast-msg">${message}</div>
      </div>
      <button class="toast-x" aria-label="Dismiss">&times;</button>
    `;

    wrap.appendChild(toast);

    function dismiss() {
      toast.classList.add("dismissing");
      setTimeout(() => toast.remove(), 250);
    }

    toast.querySelector(".toast-x").addEventListener("click", dismiss);
    toast.addEventListener("click", dismiss);
    if (duration > 0) setTimeout(dismiss, duration);
    return toast;
  }

  window.stadaersToast = {
    show:    showToast,
    success: (m, d) => showToast(m, "success", d || 4000),
    error:   (m, d) => showToast(m, "error", d || 6000),
    warning: (m, d) => showToast(m, "warning", d || 5000),
    info:    (m, d) => showToast(m, "info", d || 4000),
  };

  /* ============================================================
     FLASK FLASH MESSAGE HANDLER
     ============================================================ */
  function handleFlash() {
    const el = document.getElementById("flash-messages");
    if (!el) return;

    const raw = el.getAttribute("data-flash-messages") || el.textContent;
    if (!raw) return;

    try {
      const messages = JSON.parse(raw);
      messages.forEach(function (msg) {
        const lower = msg.toLowerCase();
        let type = "info";

        if (lower.includes("success") || lower.includes("created") || lower.includes("welcome") || lower.includes("logged in")) {
          type = "success";
        } else if (lower.includes("error") || lower.includes("invalid") || lower.includes("wrong") || lower.includes("fail")) {
          type = "error";
        } else if (lower.includes("warn") || lower.includes("already")) {
          type = "warning";
        }

        showToast(msg, type, 5000);
      });
    } catch (e) {
      // Silently handle parse errors
    }
  }

  /* ============================================================
     PROFESSIONAL NAVBAR (landing page)
     ============================================================ */
  function initNavbar() {
    const navbar = document.querySelector(".navbar");
    if (!navbar) return;

    function onScroll() {
      navbar.classList.toggle("scrolled", window.scrollY > 40);
    }
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();

    const toggler = navbar.querySelector(".navbar-toggler");
    const collapse = navbar.querySelector(".navbar-collapse");
    if (toggler && collapse) {
      toggler.addEventListener("click", function () {
        collapse.classList.toggle("open");
        const expanded = collapse.classList.contains("open");
        toggler.setAttribute("aria-expanded", expanded);
        toggler.innerHTML = expanded
          ? '<i class="bi bi-x-lg"></i>'
          : '<i class="bi bi-list"></i>';
      });

      collapse.querySelectorAll(".nav-link").forEach(function (link) {
        link.addEventListener("click", function () {
          collapse.classList.remove("open");
          toggler.setAttribute("aria-expanded", "false");
          toggler.innerHTML = '<i class="bi bi-list"></i>';
        });
      });
    }
  }

  /* ============================================================
     USER MODULE TOP NAVBAR — mobile toggle
     ============================================================ */
  function initUserNav() {
    const toggle = document.querySelector(".user-nav-toggle");
    const links  = document.querySelector(".user-nav-links");
    const right  = document.querySelector(".user-nav-right");
    if (!toggle || !links) return;

    toggle.addEventListener("click", function () {
      const isOpen = links.classList.contains("open");

      if (isOpen) {
        links.style.display = "";
        links.classList.remove("open");
        toggle.innerHTML = '<i class="bi bi-list"></i>';
      } else {
        links.style.cssText = "display:flex !important;flex-direction:column;position:absolute;top:64px;left:0;right:0;background:white;border-bottom:1px solid var(--border);padding:0.75rem 1rem;gap:0.25rem;box-shadow:var(--shadow-lg);z-index:599;";
        links.classList.add("open");
        toggle.innerHTML = '<i class="bi bi-x-lg"></i>';
      }
    });

    links.querySelectorAll(".user-nav-link").forEach(function (link) {
      link.addEventListener("click", function () {
        links.style.display = "";
        links.classList.remove("open");
        toggle.innerHTML = '<i class="bi bi-list"></i>';
      });
    });
  }

  /* ============================================================
     PASSWORD VISIBILITY TOGGLE
     ============================================================ */
  function initPasswordToggles() {
    document.querySelectorAll("[data-pw-toggle]").forEach(function (btn) {
      btn.addEventListener("click", function (e) {
        e.preventDefault();
        const targetId = btn.getAttribute("data-pw-toggle");
        const input = document.getElementById(targetId);
        if (!input) return;
        const show = input.type === "password";
        input.type = show ? "text" : "password";
        const icon = btn.querySelector("i");
        if (icon) {
          icon.className = show ? "bi bi-eye-slash" : "bi bi-eye";
        }
      });
    });
  }

  /* ============================================================
     AUTH FORM TAB TOGGLE
     ============================================================ */
  function initAuthToggle() {
    const tabs  = document.querySelectorAll(".auth-tab");
    const panes = document.querySelectorAll(".auth-form-pane");

    if (!tabs.length) return;

    tabs.forEach(function (tab) {
      tab.addEventListener("click", function () {
        const target = tab.getAttribute("data-target");

        tabs.forEach(t => t.classList.remove("active"));
        panes.forEach(p => p.classList.remove("active"));

        tab.classList.add("active");
        const pane = document.getElementById(target);
        if (pane) pane.classList.add("active");
      });
    });
  }

  /* ============================================================
     IMAGE SNAPSHOT MODAL
     ============================================================ */
  function initImageModal() {
    if (!document.getElementById("img-modal")) {
      document.body.insertAdjacentHTML("beforeend", `
        <div class="modal-overlay" id="img-modal" role="dialog" aria-modal="true" aria-label="Snapshot viewer">
          <div class="modal-box">
            <div class="modal-head">
              <h4 id="img-modal-title">Detection Snapshot</h4>
              <button class="modal-close" id="img-modal-close" aria-label="Close">&times;</button>
            </div>
            <div class="modal-body">
              <img id="img-modal-img" src="" alt="Snapshot">
            </div>
          </div>
        </div>
      `);
    }

    const modal     = document.getElementById("img-modal");
    const modalImg  = document.getElementById("img-modal-img");
    const modalTitle= document.getElementById("img-modal-title");
    const closeBtn  = document.getElementById("img-modal-close");

    function openModal(src, title) {
      modalImg.src      = src;
      modalImg.alt      = title || "Snapshot";
      modalTitle.textContent = title || "Detection Snapshot";
      modal.classList.add("open");
      document.body.style.overflow = "hidden";
    }

    function closeModal() {
      modal.classList.remove("open");
      document.body.style.overflow = "";
      setTimeout(() => { modalImg.src = ""; }, 300);
    }

    closeBtn.addEventListener("click", closeModal);
    modal.addEventListener("click", function (e) {
      if (e.target === modal) closeModal();
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") closeModal();
    });

    document.addEventListener("click", function (e) {
      const thumb = e.target.closest(".snapshot-thumb");
      if (!thumb) return;
      const src   = thumb.getAttribute("data-src") || thumb.src;
      const title = thumb.getAttribute("data-title") || "Detection Snapshot";
      if (src) openModal(src, title);
    });

    window.openSnapshotModal = openModal;
  }

  /* ============================================================
     SCROLL ANIMATIONS
     ============================================================ */
  function initScrollAnimate() {
    if (!("IntersectionObserver" in window)) return;

    const targets = document.querySelectorAll("[data-animate]");
    if (!targets.length) return;

    const io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.style.animationPlayState = "running";
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.1 });

    targets.forEach(function (el) {
      el.style.animationPlayState = "paused";
      io.observe(el);
    });
  }

  /* ============================================================
     DELETE CONFIRMATION
     ============================================================ */
  function initDeleteConfirm() {
    document.querySelectorAll("[data-confirm]").forEach(function (el) {
      el.addEventListener("click", function (e) {
        const msg = el.getAttribute("data-confirm");
        e.preventDefault();
        showConfirm(msg, function () {
          window.location.href = el.getAttribute("href");
        });
      });
    });
  }

  function showConfirm(message, onConfirm) {
    let modal = document.getElementById("confirm-modal");
    if (!modal) {
      document.body.insertAdjacentHTML("beforeend", `
        <div class="confirm-overlay" id="confirm-modal" role="dialog" aria-modal="true" aria-label="Confirm action">
          <div class="confirm-box">
            <div class="confirm-icon"><i class="bi bi-exclamation-triangle-fill"></i></div>
            <div class="confirm-copy">
              <h4>Confirm action</h4>
              <p id="confirm-message"></p>
            </div>
            <div class="confirm-actions">
              <button class="btn btn-outline" type="button" data-confirm-cancel>Cancel</button>
              <button class="btn btn-danger" type="button" data-confirm-ok>Continue</button>
            </div>
          </div>
        </div>
      `);
      modal = document.getElementById("confirm-modal");
    }

    const msgEl  = modal.querySelector("#confirm-message");
    const ok     = modal.querySelector("[data-confirm-ok]");
    const cancel = modal.querySelector("[data-confirm-cancel]");
    msgEl.textContent = message || "Are you sure you want to continue?";

    function close() {
      modal.classList.remove("open");
      ok.onclick = null;
      cancel.onclick = null;
    }

    ok.onclick = function () {
      close();
      if (typeof onConfirm === "function") onConfirm();
    };
    cancel.onclick = close;
    modal.onclick = function (e) {
      if (e.target === modal) close();
    };

    modal.classList.add("open");
  }

  /* ============================================================
     NAVBAR ACTIVE LINK DETECTION
     ============================================================ */
  function initNavActive() {
    const path = window.location.pathname.toLowerCase();

    // Top navbar links
    document.querySelectorAll(".nav-link").forEach(function (link) {
      const href = (link.getAttribute("href") || "").toLowerCase();
      if (href && href === path) link.classList.add("active");
    });

    // User nav links
    document.querySelectorAll(".user-nav-link").forEach(function (link) {
      const href = (link.getAttribute("href") || "").toLowerCase();
      if (href && href === path) link.classList.add("active");
    });

    // Sidebar links
    document.querySelectorAll(".sidebar-link").forEach(function (link) {
      const href = (link.getAttribute("href") || "").toLowerCase();
      if (href && href === path) link.classList.add("active");
    });
  }

  function initSectionNavActive() {
    const sectionLinks = Array.from(document.querySelectorAll('.navbar .nav-link[href^="#"]'));
    if (!sectionLinks.length || !("IntersectionObserver" in window)) return;

    const sections = sectionLinks
      .map(link => document.querySelector(link.getAttribute("href")))
      .filter(Boolean);

    function setActive(id) {
      document.querySelectorAll(".navbar .nav-link").forEach(link => link.classList.remove("active"));
      const active = document.querySelector(`.navbar .nav-link[href="#${id}"]`);
      if (active) active.classList.add("active");
    }

    const io = new IntersectionObserver(function (entries) {
      const visible = entries
        .filter(entry => entry.isIntersecting)
        .sort((a, b) => b.intersectionRatio - a.intersectionRatio)[0];

      if (visible) {
        setActive(visible.target.id);
      } else if (window.scrollY < 160) {
        sectionLinks.forEach(link => link.classList.remove("active"));
      }
    }, {
      rootMargin: "-22% 0px -58% 0px",
      threshold: [0.12, 0.35, 0.6],
    });

    sections.forEach(section => io.observe(section));
  }

  /* ============================================================
     INITIALIZATION
     ============================================================ */
  document.addEventListener("DOMContentLoaded", function () {
    handleFlash();
    initNavbar();
    initUserNav();
    initPasswordToggles();
    initAuthToggle();
    initImageModal();
    initScrollAnimate();
    initDeleteConfirm();
    initNavActive();
    initSectionNavActive();
  });

})();
