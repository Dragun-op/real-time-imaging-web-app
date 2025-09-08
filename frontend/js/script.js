const BASE = "http://127.0.0.1:5000";

// Load cases into dashboard table
async function loadCases() {
  const res = await fetch(`${BASE}/cases`);
  const data = await res.json();
  const tbody = document.querySelector("#casesTable tbody");
  tbody.innerHTML = "";
  data.forEach(c => {
    tbody.innerHTML += `
      <tr>
        <td>${c.id}</td>
        <td>${c.patient_id || "-"}</td>
        <td>${c.severity_score.toFixed(2)}</td>
        <td>${c.status}</td>
        <td>${new Date(c.timestamp).toLocaleString()}</td>
      </tr>`;
  });
}

// Handle file upload
document.getElementById("uploadForm").addEventListener("submit", async (e) => {
  e.preventDefault();
  const formData = new FormData(e.target);

  const res = await fetch(`${BASE}/upload`, {
    method: "POST",
    body: formData
  });

  const result = await res.json();
  document.getElementById("result").innerHTML = `
    <div class="alert alert-info">
      <strong>Response:</strong> ${JSON.stringify(result)}
    </div>`;
  
  loadCases(); // refresh table
});

// Initial load
loadCases();
