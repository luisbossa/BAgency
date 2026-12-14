/* Desplegable personalizado para los <select>.
   El <select> original se queda en el formulario (oculto) y se mantiene
   sincronizado, así que el envío y la validación siguen funcionando igual.
   Sin JavaScript se ve el <select> nativo con estilo propio (css/pages.css).
   Para dejar un select nativo, añádele el atributo data-native. */
(() => {
  const selects = document.querySelectorAll("select:not([multiple]):not([data-native])");
  if (!selects.length) return;

  const chevron =
    '<svg viewBox="0 0 16 16" focusable="false"><path d="M4 6.5 8 10.5 12 6.5" /></svg>';
  const check =
    '<svg viewBox="0 0 16 16" focusable="false"><path d="M3.5 8.5 6.5 11.5 12.5 4.5" /></svg>';
  let uid = 0;
  let openInstance = null;

  selects.forEach((select) => enhance(select));

  document.addEventListener("pointerdown", (event) => {
    if (openInstance && !openInstance.wrap.contains(event.target)) openInstance.close(false);
  });

  function enhance(select) {
    const id = select.id || `select-${++uid}`;
    const label = select.id ? document.querySelector(`label[for="${select.id}"]`) : null;
    const options = Array.from(select.options);
    // Una primera opción sin valor hace de texto de ayuda, no de opción.
    const placeholder = options[0] && options[0].value === "" ? options[0] : null;
    const choices = options.filter((option) => option !== placeholder && !option.disabled);

    const wrap = document.createElement("div");
    wrap.className = "select";
    select.parentNode.insertBefore(wrap, select);
    wrap.appendChild(select);
    select.classList.add("select-native");
    select.tabIndex = -1;
    select.setAttribute("aria-hidden", "true");

    const trigger = document.createElement("button");
    trigger.type = "button";
    trigger.className = "select-trigger";
    trigger.id = `${id}-trigger`;
    trigger.setAttribute("aria-haspopup", "listbox");
    trigger.setAttribute("aria-expanded", "false");
    trigger.innerHTML = `<span class="select-value" id="${id}-value"></span><span class="select-arrow" aria-hidden="true">${chevron}</span>`;
    const valueText = trigger.querySelector(".select-value");

    const list = document.createElement("ul");
    list.className = "select-list";
    list.id = `${id}-list`;
    list.tabIndex = -1;
    list.setAttribute("role", "listbox");
    trigger.setAttribute("aria-controls", list.id);

    if (label) {
      if (!label.id) label.id = `${id}-label`;
      label.htmlFor = trigger.id;
      trigger.setAttribute("aria-labelledby", `${label.id} ${valueText.id}`);
      list.setAttribute("aria-labelledby", label.id);
    }

    const items = choices.map((option, index) => {
      const item = document.createElement("li");
      item.className = "select-option";
      item.id = `${id}-option-${index}`;
      item.setAttribute("role", "option");
      item.dataset.value = option.value;
      item.innerHTML = `<span>${option.textContent.trim()}</span><span class="select-check" aria-hidden="true">${check}</span>`;
      list.appendChild(item);
      return item;
    });

    wrap.append(trigger, list);

    let active = -1;
    let typed = "";
    let typedTimer = 0;

    const selectedIndex = () => choices.findIndex((option) => option.value === select.value && option.selected);

    function render() {
      const index = selectedIndex();
      const empty = index === -1;
      valueText.textContent = empty ? (placeholder ? placeholder.textContent.trim() : "") : choices[index].textContent.trim();
      wrap.classList.toggle("is-empty", empty);
      items.forEach((item, i) => item.setAttribute("aria-selected", String(i === index)));
    }

    function setActive(index, scroll = true) {
      if (!items.length) return;
      active = Math.max(0, Math.min(items.length - 1, index));
      items.forEach((item, i) => item.classList.toggle("is-active", i === active));
      list.setAttribute("aria-activedescendant", items[active].id);
      if (scroll) items[active].scrollIntoView({ block: "nearest" });
    }

    function open(index) {
      if (openInstance && openInstance !== instance) openInstance.close(false);
      openInstance = instance;
      // Abre hacia arriba si no cabe debajo.
      const rect = trigger.getBoundingClientRect();
      const needed = Math.min(list.scrollHeight, 288) + 16;
      wrap.classList.toggle("opens-up", window.innerHeight - rect.bottom < needed && rect.top > needed);
      wrap.classList.add("is-open");
      trigger.setAttribute("aria-expanded", "true");
      setActive(index ?? Math.max(selectedIndex(), 0));
      list.focus({ preventScroll: true });
    }

    function close(returnFocus = true) {
      if (!wrap.classList.contains("is-open")) return;
      wrap.classList.remove("is-open");
      trigger.setAttribute("aria-expanded", "false");
      list.removeAttribute("aria-activedescendant");
      if (openInstance === instance) openInstance = null;
      if (returnFocus) trigger.focus({ preventScroll: true });
    }

    function choose(index) {
      const option = choices[index];
      if (option && !option.selected) {
        option.selected = true;
        select.dispatchEvent(new Event("input", { bubbles: true }));
        select.dispatchEvent(new Event("change", { bubbles: true }));
      }
      render();
      close();
    }

    function typeAhead(char) {
      clearTimeout(typedTimer);
      typed += char.toLowerCase();
      typedTimer = setTimeout(() => (typed = ""), 600);
      const start = typed.length === 1 ? active + 1 : active;
      const ordered = items.slice(start).concat(items.slice(0, start));
      const match = ordered.find((item) => item.textContent.trim().toLowerCase().startsWith(typed));
      return match ? items.indexOf(match) : -1;
    }

    const instance = { wrap, close };

    trigger.addEventListener("click", () => {
      if (wrap.classList.contains("is-open")) close();
      else open();
    });

    trigger.addEventListener("keydown", (event) => {
      if (event.key === "ArrowDown" || event.key === "ArrowUp") {
        event.preventDefault();
        open();
      } else if (event.key.length === 1 && /\S/.test(event.key)) {
        const index = typeAhead(event.key);
        if (index > -1) open(index);
      }
    });

    list.addEventListener("keydown", (event) => {
      switch (event.key) {
        case "ArrowDown":
          event.preventDefault();
          setActive(active + 1);
          break;
        case "ArrowUp":
          event.preventDefault();
          setActive(active - 1);
          break;
        case "Home":
        case "PageUp":
          event.preventDefault();
          setActive(0);
          break;
        case "End":
        case "PageDown":
          event.preventDefault();
          setActive(items.length - 1);
          break;
        case "Enter":
        case " ":
          event.preventDefault();
          choose(active);
          break;
        case "Escape":
          event.preventDefault();
          close();
          break;
        case "Tab":
          close(false);
          break;
        default:
          if (event.key.length === 1 && /\S/.test(event.key)) {
            const index = typeAhead(event.key);
            if (index > -1) setActive(index);
          }
      }
    });

    list.addEventListener("pointermove", (event) => {
      const item = event.target.closest(".select-option");
      if (item && items.indexOf(item) !== active) setActive(items.indexOf(item), false);
    });

    list.addEventListener("click", (event) => {
      const item = event.target.closest(".select-option");
      if (item) choose(items.indexOf(item));
    });

    list.addEventListener("focusout", (event) => {
      if (!wrap.contains(event.relatedTarget)) close(false);
    });

    // Cambios hechos desde fuera (otro script, o form.reset()).
    select.addEventListener("change", render);
    select.form?.addEventListener("reset", () => setTimeout(render));

    render();
  }
})();
