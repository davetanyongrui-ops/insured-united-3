/* ==========================================================================
   Insured United -- Global JavaScript
   Mobile menu, desktop dropdowns, active nav state, form handling
   ========================================================================== */

(function () {
  'use strict';

  /* --- DOM ready ------------------------------------------------------- */
  document.addEventListener('DOMContentLoaded', function () {
    initMobileMenu();
    initDropdowns();
    setActiveNav();
    initSmoothScroll();
    initFormHandling();
  });

  /* --- Mobile Menu Toggle ---------------------------------------------- */
  function initMobileMenu() {
    var toggle = document.querySelector('.nav-toggle');
    var nav    = document.querySelector('.nav-desktop');
    var overlay = document.getElementById('nav-overlay');
    if (!toggle || !nav) return;

    toggle.addEventListener('click', function () {
      var isOpen = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', String(isOpen));
      document.body.classList.toggle('nav-open', isOpen);
      if (overlay) overlay.classList.toggle('open', isOpen);
    });

    // Close on outside click
    document.addEventListener('click', function (e) {
      if (nav.classList.contains('open') && !nav.contains(e.target) && !toggle.contains(e.target)) {
        nav.classList.remove('open');
        toggle.setAttribute('aria-expanded', 'false');
        document.body.classList.remove('nav-open');
        if (overlay) overlay.classList.remove('open');
      }
    });

    // Close on Escape
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) {
        nav.classList.remove('open');
        toggle.setAttribute('aria-expanded', 'false');
        document.body.classList.remove('nav-open');
        if (overlay) overlay.classList.remove('open');
        toggle.focus();
      }
    });
  }

  /* --- Mobile Dropdown Accordion --------------------------------------- */
  function initDropdowns() {
    var buttons = document.querySelectorAll('.nav-btn');
    buttons.forEach(function (btn) {
      btn.addEventListener('click', function (e) {
        // Only affect mobile dropdown toggles
        if (window.innerWidth > 960) return;
        e.preventDefault();

        var parent   = btn.parentElement;
        var dropdown = parent.querySelector('.dropdown');
        if (!dropdown) return;

        // Close other open dropdowns
        buttons.forEach(function (otherBtn) {
          if (otherBtn !== btn) {
            var otherDropdown = otherBtn.parentElement.querySelector('.dropdown');
            if (otherDropdown) otherDropdown.closest('li').classList.remove('mobile-open');
            otherBtn.classList.remove('arrow-up');
          }
        });

        parent.classList.toggle('mobile-open');
        btn.classList.toggle('arrow-up');
      });
    });

    // Auto-close menu when a nav item is tapped on mobile
    var allNavItems = document.querySelectorAll('.nav-desktop .dropdown a, .nav-desktop > li > a');
    allNavItems.forEach(function (link) {
      link.addEventListener('click', function () {
        if (window.innerWidth <= 960 && nav.classList.contains('open')) {
          setTimeout(function () {
            nav.classList.remove('open');
            toggle.setAttribute('aria-expanded', 'false');
            document.body.classList.remove('nav-open');
            if (overlay) overlay.classList.remove('open');
          }, 150);
        }
      });
    });
    var resizeTimer;
    window.addEventListener('resize', function () {
      clearTimeout(resizeTimer);
      resizeTimer = setTimeout(function () {
        if (window.innerWidth > 960) {
          document.querySelectorAll('.mobile-open').forEach(function (el) { el.classList.remove('mobile-open'); });
          document.querySelectorAll('.nav-btn.arrow-up').forEach(function (el) { el.classList.remove('arrow-up'); });
        }
      }, 150);
    });
  }

  /* --- Active Nav State ------------------------------------------------ */
  function setActiveNav() {
    var currentPath = window.location.pathname;
    // Normalize: remove trailing index.html, convert to just filename
    var currentPage = currentPath.replace(/\/index\.html$/, '/').replace(/^\//, '');
    if (currentPage === '') currentPage = 'index.html';

    var navLinks = document.querySelectorAll('.nav-desktop a.nav-link');
    navLinks.forEach(function (link) {
      var href = link.getAttribute('href');
      if (!href) return;
      // Normalize the href
      var hrefPage = href.replace(/\/index\.html$/, '/').replace(/^\//, '');
      if (hrefPage === '') hrefPage = 'index.html';
      
      if (currentPage === hrefPage) {
        link.classList.add('active');
      }
    });
  }

  /* --- Smooth Scroll (for anchor links) -------------------------------- */
  function initSmoothScroll() {
    document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
      anchor.addEventListener('click', function (e) {
        var targetId = this.getAttribute('href');
        if (targetId === '#') return;
        var target = document.querySelector(targetId);
        if (target) {
          e.preventDefault();
          var headerH = parseInt(getComputedStyle(document.documentElement).getPropertyValue('--nav-h'), 10) || 72;
          window.scrollTo({ top: target.getBoundingClientRect().top + window.scrollY - headerH, behavior: 'smooth' });
        }
      });
    });
  }

  /* --- Form Handling --------------------------------------------------- */
  function initFormHandling() {
    var form = document.querySelector('#contact-form');
    if (!form) return;

    form.addEventListener('submit', function (e) {
      e.preventDefault();

      // Basic validation
      var fields = form.querySelectorAll('[required]');
      var valid  = true;
      fields.forEach(function (field) {
        if (!field.value.trim()) {
          field.style.borderColor = '#E53E3E';
          valid = false;
        } else {
          field.style.borderColor = '';
        }
      });

      if (!valid) return;

      // Simulated submit (replace with real endpoint)
      var btn    = form.querySelector('button[type="submit"]');
      var origText = btn.textContent;
      btn.disabled = true;
      btn.textContent = 'Sending...';

      setTimeout(function () {
        btn.textContent = 'Message Sent';
        btn.style.background = '#38A169';
        form.reset();
        setTimeout(function () {
          btn.disabled = false;
          btn.textContent = origText;
          btn.style.background = '';
        }, 3000);
      }, 1200);
    });

    // Remove red border on input
    form.querySelectorAll('input, select, textarea').forEach(function (field) {
      field.addEventListener('input', function () {
        this.style.borderColor = '';
      });
    });
  }

})();
