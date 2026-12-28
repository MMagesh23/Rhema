(() => {
  const menu = document.querySelector(".menu-btn");
  document.documentElement.classList.add("enhanced");
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && menu.getAttribute("aria-expanded") === "true") {
      menu.click();
      menu.focus();
    }
  });

  function choices(selector, render) {
    const group = document.querySelector(selector);
    const buttons = [...group.querySelectorAll("button")];
    const select = (index) => {
      buttons.forEach((button, i) => button.setAttribute("aria-pressed", String(i === index)));
      render(index);
    };
    buttons.forEach((button, i) => button.addEventListener("click", () => select(i)));
    group.hidden = false;
    return select;
  }

  // Only illustrative data. Keep the initial dashboard available without JavaScript.
  const preview = document.querySelector("#dashboard");
  const gym = [...preview.children];
  const samples = [
    null,
    {
      title: "Church overview",
      name: "CBMS",
      menu: ["Families", "Believers", "Reminders", "Reports", "Settings"],
      stats: [
        ["Families", "128"],
        ["Believers", "436"],
        ["Birthdays", "12"],
      ],
      heading: "Upcoming reminders",
      rows: [
        ["Monday", "Birthday", "2 people"],
        ["Wednesday", "Anniversary", "1 couple"],
        ["Friday", "Birthday", "3 people"],
      ],
      note: "Weekly report ready",
      detail: "Family and believer records",
    },
    {
      title: "VBS overview",
      name: "VBS",
      menu: ["Students", "Classes", "Attendance", "Reports", "Settings"],
      stats: [
        ["Registered", "120"],
        ["Present", "114"],
        ["Attendance", "95%"],
      ],
      heading: "Attendance by class",
      rows: [
        ["Beginner", "28 / 30", "93%"],
        ["Primary", "30 / 30", "100%"],
        ["Junior", "29 / 30", "97%"],
        ["Inter", "27 / 30", "90%"],
      ],
      note: "Attendance recorded",
      detail: "4 classes · 114 students present",
    },
  ];
  choices(".tabs", (index) => {
    if (!index) {
      preview.replaceChildren(...gym);
      return;
    }
    const sample = samples[index];
    const screen = gym[0].cloneNode(true);
    const notification = gym[1].cloneNode(true);
    screen.querySelector(".side b").textContent = "Rhema " + sample.name;
    screen.querySelectorAll(".side div").forEach((item, i) => {
      if (i) item.textContent = sample.menu[i - 1];
    });
    const main = screen.querySelector(".main");
    main.querySelector("strong").textContent = sample.title;
    main.querySelectorAll(".stats div").forEach((card, i) => {
      const value = document.createElement("strong");
      value.textContent = sample.stats[i][1];
      card.replaceChildren(sample.stats[i][0], value);
    });
    const panel = main.querySelector(".panel");
    panel.nextElementSibling.remove();
    const heading = document.createElement("b");
    heading.textContent = sample.heading;
    panel.replaceChildren(heading);
    for (const entry of sample.rows) {
      const row = document.createElement("div");
      row.className = "row between sample";
      for (const field of entry) {
        const span = document.createElement("span");
        span.textContent = field;
        row.append(span);
      }
      panel.append(row);
    }
    notification.querySelector("b").textContent = sample.note;
    notification.querySelector("small").textContent = sample.detail;
    preview.replaceChildren(screen, notification);
  });

  const walkthrough = [
    [
      "Register a member",
      "Member ID",
      "GYM-024",
      "Status",
      "Registered",
      "Member profile created.",
      "Choose Plan",
    ],
    [
      "Choose a plan",
      "Duration",
      "12 months",
      "Plan fee",
      "₹12,000",
      "Annual membership selected.",
      "Record Payment",
    ],
    [
      "Record payment",
      "Payment method",
      "UPI",
      "Amount received",
      "₹12,000",
      "Payment saved. Your invoice is ready.",
      "View Invoice",
    ],
    [
      "Invoice #024",
      "Paid via UPI",
      "₹12,000",
      "Balance due",
      "₹0",
      "Invoice generated.",
      "Review Collections",
    ],
    [
      "Collections",
      "Payments",
      "1",
      "Total collected",
      "₹12,000",
      "Payment included in collections.",
      "Restart Demo",
    ],
  ];
  const next = document.querySelector("#next-step");
  const invoice = document.querySelector(".invoice");
  const fields = invoice.querySelectorAll(".between");
  let current = 2;
  const showStep = choices(".steps", (index) => {
    current = index;
    const [title, label, value, total, amount, note, action] = walkthrough[index];
    fields[0].querySelector("h3").textContent = title;
    const detail = document.createElement("b");
    detail.textContent = value;
    fields[3].replaceChildren(label, detail);
    const sum = document.createElement("h3");
    sum.textContent = amount;
    fields[4].replaceChildren(total, sum);
    invoice.querySelector(".receipt").textContent = "✓ " + note;
    next.textContent = action + " →";
  });
  next.hidden = false;
  next.addEventListener("click", () => showStep((current + 1) % walkthrough.length));
})();
