const USERS_KEY = "nexora_demo_users";
const SESSION_KEY = "nexora_demo_session";
const ENQUIRIES_KEY = "nexora_demo_enquiries";
const read = (key, fallback) => { try { return JSON.parse(localStorage.getItem(key)) ?? fallback; } catch { return fallback; } };
const write = (key, value) => localStorage.setItem(key, JSON.stringify(value));
const currentUser = () => read(SESSION_KEY, null);

document.getElementById("registerForm")?.addEventListener("submit", (event) => {
  event.preventDefault();
  const name = document.getElementById("fullName").value.trim();
  const company = document.getElementById("companyName").value.trim();
  const email = document.getElementById("registerEmail").value.trim().toLowerCase();
  const phone = document.getElementById("phone").value.trim();
  const password = document.getElementById("registerPassword").value;
  const users = read(USERS_KEY, []);
  const message = document.getElementById("registerMessage");
  if (users.some(user => user.email === email)) { message.textContent = "An account with this email already exists. Please sign in."; return; }
  users.push({ name, company, email, phone, password });
  write(USERS_KEY, users);
  write(SESSION_KEY, { name, company, email, phone });
  window.location.href = "dashboard.html";
});

document.getElementById("loginForm")?.addEventListener("submit", (event) => {
  event.preventDefault();
  const email = document.getElementById("loginEmail").value.trim().toLowerCase();
  const password = document.getElementById("loginPassword").value;
  const user = read(USERS_KEY, []).find(item => item.email === email && item.password === password);
  const message = document.getElementById("loginMessage");
  if (!user) { message.textContent = "We couldn't find a matching demo account. Check your details or register first."; return; }
  const { name, company, phone } = user;
  write(SESSION_KEY, { name, company, email, phone });
  window.location.href = "dashboard.html";
});

document.getElementById("logoutBtn")?.addEventListener("click", () => {
  localStorage.removeItem(SESSION_KEY);
  window.location.href = "index.html";
});

if (document.getElementById("profileDetails")) {
  const user = currentUser();
  if (!user) window.location.href = "login.html";
  else {
    document.getElementById("welcomeName").textContent = (user.name || "there").split(" ")[0];
    document.getElementById("userName").textContent = user.name || "Client";
    document.getElementById("userInitial").textContent = (user.name || "N").charAt(0).toUpperCase();
    const fields = [["Full name", user.name], ["Company", user.company || "Not provided"], ["Email address", user.email], ["Phone number", user.phone || "Not provided"]];
    document.getElementById("profileDetails").innerHTML = fields.map(([label, value]) => `<div class="detail-item"><small>${label}</small><strong>${escapeHTML(value)}</strong></div>`).join("");
    renderEnquiries(user.email);
  }
}

function escapeHTML(value) {
  return String(value ?? "").replace(/[&<>"']/g, char => ({ "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;" }[char]));
}
function renderEnquiries(email) {
  const items = read(ENQUIRIES_KEY, []).filter(item => item.email === email).reverse();
  document.getElementById("enquiryCount").textContent = items.length;
  document.getElementById("enquiryList").innerHTML = items.length ? items.map(item => `<div class="enquiry-item"><span><strong>${escapeHTML(item.subject)}</strong><small>${escapeHTML(item.service)} · ${escapeHTML(item.date)}</small></span><span class="status-pill">Submitted</span></div>`).join("") : '<div class="empty-state">No enquiries yet. Your submitted enquiries will appear here.</div>';
}

document.getElementById("enquiryForm")?.addEventListener("submit", (event) => {
  event.preventDefault();
  const user = currentUser();
  if (!user) { window.location.href = "login.html"; return; }
  const item = { email: user.email, service: document.getElementById("serviceType").value, subject: document.getElementById("enquirySubject").value.trim(), description: document.getElementById("enquiryDescription").value.trim(), date: new Date().toLocaleDateString("en-IN") };
  const items = read(ENQUIRIES_KEY, []);
  items.push(item);
  write(ENQUIRIES_KEY, items);
  document.getElementById("enquiryMessage").textContent = "Your demo enquiry has been saved. Taking you back to your workspace…";
  setTimeout(() => window.location.href = "dashboard.html", 900);
});
