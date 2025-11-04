
const BASE = "http://127.0.0.1:5000";

async function postJSON(path, data) {
  const res = await fetch(BASE + path, {
    method: "POST",
    credentials: "include", // include cookies for session
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data)
  });
  return res.json();
}

async function getJSON(path, method = "GET") {
  const res = await fetch(BASE + path, {
    method,
    credentials: "include"
  });
  return res.json();
}

// Register
document.getElementById("btn-register").onclick = async () => {
  const username = document.getElementById("reg-username").value;
  const email = document.getElementById("reg-email").value;
  const password = document.getElementById("reg-password").value;
  const result = await postJSON("/register", { username, email, password });
  document.getElementById("reg-result").innerText = JSON.stringify(result);
};

// Login
document.getElementById("btn-login").onclick = async () => {
  const email = document.getElementById("login-email").value;
  const password = document.getElementById("login-password").value;
  const result = await postJSON("/login", { email, password });
  document.getElementById("login-result").innerText = JSON.stringify(result);
};

// Get profile
document.getElementById("btn-profile").onclick = async () => {
  const result = await getJSON("/profile");
  document.getElementById("profile-result").innerText = JSON.stringify(result, null, 2);
};

// Logout
document.getElementById("btn-logout").onclick = async () => {
  const result = await getJSON("/logout");
  document.getElementById("profile-result").innerText = JSON.stringify(result);
};

// Delete account
document.getElementById("btn-delete").onclick = async () => {
  const result = await getJSON("/delete", "DELETE");
  document.getElementById("profile-result").innerText = JSON.stringify(result);
};
