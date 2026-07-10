// Minimal enhancement layer. No frameworks.

// Mark active nav link.
(function () {
  const path = location.pathname.replace(/\/index\.html$/, "/");
  document.querySelectorAll(".nav a").forEach((a) => {
    const href = a.getAttribute("href");
    const normalised = href.replace(/\/index\.html$/, "/");
    if (
      normalised === path ||
      (normalised !== "/" && path.startsWith(normalised))
    ) {
      a.setAttribute("aria-current", "page");
    }
  });
})();

// Newsletter form: confirmation UI. Replace form.action with your provider's
// endpoint (Buttondown / ConvertKit / Mailchimp / Beehiiv) — the JS below just
// swaps the form for a confirmation and does not intercept when action is set.
(function () {
  document.querySelectorAll(".subscribe__form").forEach((form) => {
    form.addEventListener("submit", (event) => {
      if (!form.action || form.action.endsWith("#")) {
        event.preventDefault();
        const email = form.querySelector('input[type="email"]').value.trim();
        if (!email) return;
        const wrap = form.parentElement;
        const done = document.createElement("p");
        done.className = "subscribe__note";
        done.textContent =
          "Received. Confirmation to " + email + " when the list is live.";
        form.replaceWith(done);
        void wrap;
      }
    });
  });
})();

// Current year for footer.
document.querySelectorAll("[data-year]").forEach((el) => {
  el.textContent = new Date().getFullYear();
});

// Credential card: flip on tap/Enter/Space, subtle tilt on pointer move.
(function () {
  const card = document.getElementById("idcard");
  if (!card) return;

  function flip() {
    card.style.transform = "";
    const flipped = card.classList.toggle("is-flipped");
    card.setAttribute("aria-pressed", String(flipped));
  }

  card.addEventListener("click", (e) => {
    // Let the email link work without flipping back.
    if (e.target.closest("a")) return;
    flip();
  });

  card.addEventListener("keydown", (e) => {
    if (e.key === "Enter" || e.key === " ") {
      e.preventDefault();
      flip();
    }
  });

  // Tilt — desktop pointers only, and never against reduced-motion.
  const fineMotion =
    window.matchMedia("(pointer: fine)").matches &&
    !window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  if (fineMotion) {
    const scene = card.parentElement;
    let raf = null;

    scene.addEventListener("mousemove", (e) => {
      if (raf) return;
      raf = requestAnimationFrame(() => {
        raf = null;
        const r = card.getBoundingClientRect();
        const x = (e.clientX - r.left) / r.width - 0.5;
        const y = (e.clientY - r.top) / r.height - 0.5;
        const base = card.classList.contains("is-flipped") ? 180 : 0;
        card.style.transform =
          "rotateY(" + (base + x * 7) + "deg) rotateX(" + (-y * 7) + "deg)";
      });
    });

    scene.addEventListener("mouseleave", () => {
      card.style.transform = "";
    });
  }
})();
