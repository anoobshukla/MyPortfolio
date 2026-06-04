const themeToggle = document.querySelector("[data-theme-toggle]");

if (themeToggle) {
  themeToggle.addEventListener("click", () => {
    const isDark = document.documentElement.classList.toggle("dark");
    localStorage.theme = isDark ? "dark" : "light";
  });
}

const searchInput = document.querySelector("[data-project-search]");
const filterInput = document.querySelector("[data-project-filter]");
const projectCards = [...document.querySelectorAll("[data-project-grid] .project-filter-card")];

function filterProjects() {
  const query = (searchInput?.value || "").toLowerCase();
  const category = filterInput?.value || "all";

  projectCards.forEach((card) => {
    const matchesSearch = card.dataset.search.toLowerCase().includes(query);
    const matchesCategory = category === "all" || card.dataset.category === category;
    card.hidden = !(matchesSearch && matchesCategory);
  });
}

searchInput?.addEventListener("input", filterProjects);
filterInput?.addEventListener("change", filterProjects);

const contactForm = document.querySelector("[data-contact-form]");
const contactStatus = document.querySelector("[data-contact-status]");

contactForm?.addEventListener("submit", async (event) => {
  event.preventDefault();
  contactStatus.textContent = "Sending...";
  const formData = new FormData(contactForm);

  try {
    const response = await fetch("/contact", {
      method: "POST",
      body: formData
    });
    const result = await response.json();
    contactStatus.textContent = result.message || "Message sent.";
    contactForm.reset();
  } catch (error) {
    contactStatus.textContent = "Could not send right now. Please email me directly.";
  }
});

const newsletterForm = document.querySelector("[data-newsletter]");
newsletterForm?.addEventListener("submit", (event) => {
  event.preventDefault();
  const input = newsletterForm.querySelector("input");
  input.value = "";
  input.placeholder = "Subscribed locally";
});
