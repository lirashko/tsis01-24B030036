const languageControls = document.querySelector(".languages");

languageControls.addEventListener("submit", (event) => {
  if (!window.location.hash) return;

  event.preventDefault();
  const destination = new URL(event.target.action);
  destination.hash = window.location.hash;
  window.location.assign(destination);
});
