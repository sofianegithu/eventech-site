// Eventech — deliberately small, progressive enhancements. No runtime dependencies.
(() => {
  "use strict";
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  const nav = document.querySelector(".nav");
  const links = nav?.querySelector(".nav__links");
  let menu = nav?.querySelector(".menu-toggle");

  // The same accessible navigation behavior on the homepage and editorial pages.
  if (nav && links) {
    if (!links.id) links.id = "primary-navigation";
    if (!menu) {
      menu = document.createElement("button");
      menu.className = "menu-toggle";
      menu.setAttribute("aria-label", "Open navigation");
      menu.setAttribute("aria-expanded", "false");
      menu.setAttribute("aria-controls", links.id);
      menu.innerHTML = "<span></span><span></span>";
      nav.querySelector(".nav__inner").append(menu);
    }
    const closeMenu = () => {
      links.classList.remove("is-open");
      menu.setAttribute("aria-expanded", "false");
      menu.setAttribute("aria-label", "Open navigation");
    };
    menu.addEventListener("click", () => {
      const open = menu.getAttribute("aria-expanded") !== "true";
      links.classList.toggle("is-open", open);
      menu.setAttribute("aria-expanded", String(open));
      menu.setAttribute(
        "aria-label",
        open ? "Close navigation" : "Open navigation",
      );
    });
    nav.addEventListener("click", (event) => {
      if (event.target.closest("a")) closeMenu();
    });
    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && links.classList.contains("is-open")) {
        closeMenu();
        menu.focus();
      }
    });
    document.addEventListener("click", (event) => {
      if (!nav.contains(event.target)) closeMenu();
    });
    window
      .matchMedia("(min-width: 761px)")
      .addEventListener("change", closeMenu);
    const scrollState = () =>
      nav.classList.toggle("is-scrolled", window.scrollY > 8);
    window.addEventListener("scroll", scrollState, { passive: true });
    scrollState();
  }

  // Content is visible without JavaScript. Animate only below-the-fold elements.
  if ("IntersectionObserver" in window && !reduceMotion.matches) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.08 },
    );
    document.querySelectorAll("[data-reveal]").forEach((element) => {
      if (element.getBoundingClientRect().top > window.innerHeight) {
        element.classList.add("will-reveal");
        observer.observe(element);
      }
    });
  }

  // A real form submission, with pending, success, and recoverable error states.
  const form = document.getElementById("contact-form");
  if (form) {
    const sent = document.getElementById("cta-sent");
    const error = document.getElementById("cta-error");
    const button = form.querySelector('button[type="submit"]');
    const originalLabel = button.innerHTML;
    form.addEventListener("submit", async (event) => {
      event.preventDefault();
      if (!form.reportValidity() || button.disabled) return;
      sent.hidden = true;
      error.hidden = true;
      const data = new FormData(form);
      if (data.get("_honey")) {
        sent.hidden = false;
        form.reset();
        return;
      }
      button.disabled = true;
      button.textContent = "Sending your note…";
      form.setAttribute("aria-busy", "true");
      const controller = new AbortController();
      const timeout = window.setTimeout(() => controller.abort(), 20000);
      try {
        const response = await fetch(
          "https://formsubmit.co/ajax/help@eventech.cloud",
          {
            method: "POST",
            body: data,
            headers: { Accept: "application/json" },
            signal: controller.signal,
          },
        );
        if (!response.ok) throw new Error("Submission failed");
        const result = await response.json();
        if (result.success !== true && result.success !== "true")
          throw new Error("Submission rejected");
        sent.hidden = false;
        form.reset();
      } catch {
        // Keep the user's message intact so they can retry or send it by email.
        error.hidden = false;
      } finally {
        window.clearTimeout(timeout);
        button.disabled = false;
        button.innerHTML = originalLabel;
        form.removeAttribute("aria-busy");
      }
    });
  }
})();
