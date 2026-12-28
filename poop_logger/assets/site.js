// The Bristol band on the home page: tap a type to read about it. Works without JS as plain tiles.
(() => {
  const data = document.getElementById("bristol-data");
  if (!data) return;
  const types = JSON.parse(data.textContent);
  const h = document.getElementById("ro-h"), p = document.getElementById("ro-p");
  const buttons = document.querySelectorAll(".scale button");
  buttons.forEach((b) => b.addEventListener("click", () => {
    const t = types[b.dataset.t];
    buttons.forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
    h.textContent = `Type ${b.dataset.t}: ${t.name}`;
    p.textContent = `${t.looks}. ${t.means}`;
  }));
})();
