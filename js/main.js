(() => {
  document.documentElement.classList.add("has-js");

  const header = document.querySelector(".site-header");
  const toggle = document.querySelector(".nav-toggle");
  const nav = document.querySelector(".site-nav");

  const onScroll = () => {
    if (!header) return;
    header.classList.toggle("is-scrolled", window.scrollY > 20);
  };
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  if (toggle && nav) {
    toggle.addEventListener("click", () => {
      const open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", String(open));
    });
    nav.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", () => {
        nav.classList.remove("is-open");
        toggle.setAttribute("aria-expanded", "false");
      });
    });
  }

  const reveals = document.querySelectorAll(".reveal");
  const showAllReveals = () => {
    reveals.forEach((el) => el.classList.add("is-visible"));
  };

  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            io.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.08, rootMargin: "0px 0px -10px 0px" }
    );
    reveals.forEach((el) => io.observe(el));
    // Fallback so content never stays hidden
    window.setTimeout(showAllReveals, 1800);
  } else {
    showAllReveals();
  }

  const form = document.querySelector(".prayer-form");
  if (form) {
    form.addEventListener("submit", async (event) => {
      event.preventDefault();
      const note = form.querySelector(".form-note");
      const action = form.getAttribute("action");
      const data = new FormData(form);
      try {
        if (action && action.includes("formsubmit.co")) {
          await fetch(action, {
            method: "POST",
            body: data,
            headers: { Accept: "application/json" },
          });
        }
        if (note) {
          note.textContent =
            "Thank you. Your prayer request has been sent to our team.";
        }
        form.reset();
      } catch (err) {
        if (note) {
          note.textContent =
            "We could not send that just now. Email info@plwooden.org and we will pray with you.";
        }
      }
    });
  }
})();
