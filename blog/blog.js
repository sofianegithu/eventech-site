// Progressive enhancement: all stories and links work without JavaScript.
(() => {
  "use strict";
  const controls = document.querySelector(".j-controls");
  if (!controls) return;
  const cards = [...document.querySelectorAll(".j-stories .j-card")];
  const filters = [...controls.querySelectorAll("[data-filter]")];
  const search = document.getElementById("journal-search");
  const empty = document.querySelector(".j-empty");
  const status = document.querySelector(".j-result-count");
  let category = "all";
  const normalize = (text) =>
    text
      .toLocaleLowerCase()
      .normalize("NFKD")
      .replace(/[\u0300-\u036f]/g, "");
  const apply = () => {
    const terms = normalize(search.value.trim()).split(/\s+/).filter(Boolean);
    let count = 0;
    cards.forEach((card) => {
      const text = normalize(card.textContent);
      const show =
        (category === "all" || card.dataset.category === category) &&
        terms.every((term) => text.includes(term));
      card.hidden = !show;
      if (show) count += 1;
    });
    filters.forEach((button) =>
      button.setAttribute(
        "aria-pressed",
        String(button.dataset.filter === category),
      ),
    );
    empty.hidden = count !== 0;
    status.textContent = `${count} ${count === 1 ? "story" : "stories"} found${category === "all" ? "" : ` in ${category}`}.`;
  };
  filters.forEach((button) =>
    button.addEventListener("click", () => {
      category = button.dataset.filter;
      apply();
    }),
  );
  search.addEventListener("input", apply);
  document.getElementById("journal-reset").addEventListener("click", () => {
    category = "all";
    search.value = "";
    apply();
    search.focus();
  });
  controls.hidden = false;
  apply();
})();
