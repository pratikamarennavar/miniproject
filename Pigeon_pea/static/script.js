// // ---------- DARK MODE TOGGLE ----------
// const toggleBtn = document.getElementById("themeToggle");
// if (toggleBtn) {
//   toggleBtn.addEventListener("click", () => {
//     document.body.classList.toggle("dark-mode");
//     localStorage.setItem("theme", document.body.classList.contains("dark-mode") ? "dark" : "light");
//   });
// }

// // Apply saved theme
// window.addEventListener("DOMContentLoaded", () => {
//   if (localStorage.getItem("theme") === "dark") {
//     document.body.classList.add("dark-mode");
//   }
// });

// ---------- IMAGE PREVIEW ----------
function previewImage(event) {
  const preview = document.getElementById("preview");
  const file = event.target.files[0];
  if (file) {
    const reader = new FileReader();
    reader.onload = () => {
      preview.src = reader.result;
      preview.style.display = "block";
    };
    reader.readAsDataURL(file);
  }
}
