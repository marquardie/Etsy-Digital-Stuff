const serviceCards = document.querySelectorAll(".service-card");
const serviceSelect = document.querySelector("#serviceSelect");
const selectedService = document.querySelector("#selectedService");
const selectedPrice = document.querySelector("#selectedPrice");
const form = document.querySelector(".appointment-form");
const formStatus = document.querySelector("#formStatus");
const breathText = document.querySelector("#breathText");

const priceFormatter = new Intl.NumberFormat("uk-UA");

function formatPrice(value) {
  return `${priceFormatter.format(Number(value))} грн`;
}

function setService(serviceName, price) {
  selectedService.textContent = serviceName;
  selectedPrice.textContent = formatPrice(price);
  serviceSelect.value = serviceName;

  serviceCards.forEach((card) => {
    card.classList.toggle("active", card.dataset.service === serviceName);
  });
}

serviceCards.forEach((card) => {
  card.querySelector(".choose-service").addEventListener("click", () => {
    setService(card.dataset.service, card.dataset.price);
    document.querySelector("#appointment").scrollIntoView({ behavior: "smooth" });
  });
});

serviceSelect.addEventListener("change", (event) => {
  const option = event.target.selectedOptions[0];
  setService(option.value, option.dataset.price);
});

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const formData = new FormData(form);
  const name = formData.get("name").trim();
  const service = formData.get("service");

  formStatus.textContent = `${name}, заявка на послугу “${service}” підготовлена. Viktoriia Ischuk звʼяжеться з вами.`;
  form.reset();
  setService("Психіатр", 2200);
});

const breathStates = ["вдих", "пауза", "видих", "пауза"];
let breathIndex = 0;

setInterval(() => {
  breathIndex = (breathIndex + 1) % breathStates.length;
  breathText.textContent = breathStates[breathIndex];
}, 2500);
