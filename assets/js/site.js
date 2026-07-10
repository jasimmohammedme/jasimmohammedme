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
