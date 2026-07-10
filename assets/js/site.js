// Newsletter form: confirmation UI. Replace form.action with your provider's
// endpoint (Buttondown / ConvertKit / Beehiiv) — the JS below only intercepts
// while action is unset.
(function () {
  document.querySelectorAll(".subscribe__form").forEach((form) => {
    form.addEventListener("submit", (event) => {
      if (!form.action || form.action.endsWith("#")) {
        event.preventDefault();
        const email = form.querySelector('input[type="email"]').value.trim();
        if (!email) return;
        const done = document.createElement("p");
        done.className = "subscribe__note";
        done.textContent =
          "Received. Confirmation to " + email + " when the list is live.";
        form.replaceWith(done);
      }
    });
  });
})();

// Current year for footer.
document.querySelectorAll("[data-year]").forEach((el) => {
  el.textContent = new Date().getFullYear();
});
