/**
 * Formulario de presupuesto (contacto.html)
 *  - Marca el servicio que llega en la URL: contacto.html?servicio=web|tienda|software|diseno
 *  - Valida los campos obligatorios y muestra los errores junto a cada campo.
 *  - Envío:
 *      - Si el <form> tiene data-endpoint (p. ej. una URL de Formspree), lo envía por fetch.
 *      - Si no, abre el correo del usuario con la solicitud ya redactada.
 */
(() => {
  const form = document.getElementById("quote-form");

  if (!form) {
    return;
  }

  const success = document.getElementById("quote-success");
  const submitButton = form.querySelector('[type="submit"]');
  const recipient = form.dataset.recipient || "bstudio@gmail.com";

  /* ---------- Servicio preseleccionado desde la URL ---------- */

  const requestedService = new URLSearchParams(window.location.search).get("servicio");

  if (requestedService) {
    const option = form.querySelector(`input[name="servicio"][value="${CSS.escape(requestedService)}"]`);

    if (option) {
      option.checked = true;
    }
  }

  /* ---------- Validación ---------- */

  const messages = {
    servicio: "Elige una opción para orientarte mejor.",
    nombre: "Escribe tu nombre.",
    email: "Escribe un correo válido para poder responderte.",
    privacidad: "Necesitamos tu aceptación para responderte.",
  };

  function setError(name, message) {
    const error = form.querySelector(`[data-error-for="${name}"]`);
    const fields = form.querySelectorAll(`[name="${name}"]`);

    fields.forEach((field) => field.setAttribute("aria-invalid", String(Boolean(message))));

    if (!error) {
      return;
    }

    const isNew = Boolean(message) && error.textContent !== message;
    error.textContent = message || "";
    error.classList.toggle("is-shown", Boolean(message));

    // Reinicia la animación de entrada cada vez que aparece un error nuevo.
    if (isNew) {
      error.classList.remove("is-shown");
      void error.offsetWidth;
      error.classList.add("is-shown");
    }
  }

  function validateField(name) {
    const fields = form.querySelectorAll(`[name="${name}"]`);
    let valid = true;

    if (fields[0]?.type === "radio") {
      valid = Array.from(fields).some((field) => field.checked);
    } else if (fields[0]?.type === "checkbox") {
      valid = fields[0].checked;
    } else if (fields[0]) {
      valid = fields[0].value.trim() !== "" && fields[0].checkValidity();
    }

    setError(name, valid ? "" : messages[name]);
    return valid;
  }

  const requiredNames = Object.keys(messages);

  // Revalida en vivo solo los campos que ya mostraron un error.
  form.addEventListener("input", (event) => {
    const { name } = event.target;

    if (requiredNames.includes(name) && event.target.getAttribute("aria-invalid") === "true") {
      validateField(name);
    }
  });

  form.addEventListener("change", (event) => {
    const { name } = event.target;

    if (requiredNames.includes(name)) {
      validateField(name);
    }
  });

  /* ---------- Envío ---------- */

  function buildEmail(data) {
    const service = form.querySelector(`input[name="servicio"][value="${CSS.escape(data.get("servicio") || "")}"]`);
    const stage = form.querySelector(`input[name="etapa"]:checked`);
    const timing = form.querySelector('select[name="plazo"]');
    const serviceLabel = service?.dataset.label || "Proyecto web";

    const lines = [
      `Hola, equipo de Bstudio:`,
      ``,
      `Me gustaría recibir un presupuesto.`,
      ``,
      `Servicio: ${serviceLabel}`,
      stage ? `Punto de partida: ${stage.dataset.label}` : null,
      timing?.value ? `Plazo deseado: ${timing.options[timing.selectedIndex].text}` : null,
      ``,
      `Nombre: ${data.get("nombre")}`,
      data.get("empresa") ? `Empresa: ${data.get("empresa")}` : null,
      `Correo: ${data.get("email")}`,
      data.get("telefono") ? `Teléfono / WhatsApp: ${data.get("telefono")}` : null,
      ``,
      data.get("mensaje") ? `Sobre el proyecto:\n${data.get("mensaje")}` : null,
    ].filter((line) => line !== null);

    const subject = `Solicitud de presupuesto: ${serviceLabel}`;
    return `mailto:${recipient}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(lines.join("\n"))}`;
  }

  function showSuccess(viaEmail) {
    form.hidden = true;

    if (success) {
      success.hidden = false;
      success.querySelector("[data-success-email]")?.toggleAttribute("hidden", !viaEmail);
      success.querySelector("[data-success-sent]")?.toggleAttribute("hidden", viaEmail);
      success.focus();
    }
  }

  form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const results = requiredNames.map(validateField);

    if (results.includes(false)) {
      const firstInvalid = form.querySelector('[aria-invalid="true"]');
      firstInvalid?.focus();
      return;
    }

    const data = new FormData(form);
    const endpoint = form.dataset.endpoint;

    if (!endpoint) {
      window.location.href = buildEmail(data);
      showSuccess(true);
      return;
    }

    submitButton.disabled = true;
    submitButton.classList.add("is-loading");

    try {
      const response = await fetch(endpoint, {
        method: "POST",
        body: data,
        headers: { Accept: "application/json" },
      });

      if (!response.ok) {
        throw new Error(`HTTP ${response.status}`);
      }

      showSuccess(false);
    } catch {
      // Si el servicio falla, no se pierde la solicitud: se abre el correo.
      window.location.href = buildEmail(data);
      showSuccess(true);
    } finally {
      submitButton.disabled = false;
      submitButton.classList.remove("is-loading");
    }
  });
})();
