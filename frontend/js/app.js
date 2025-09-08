const API_BASE = "http://127.0.0.1:5000"; // Flask backend

document.addEventListener("DOMContentLoaded", () => {
  // ---------------- UPLOAD PAGE ----------------
  const uploadForm = document.getElementById("upload-form");
  if (uploadForm) {
    uploadForm.addEventListener("submit", async (e) => {
      e.preventDefault();

      const fileInput = document.getElementById("file-input");
      const patientName = document.getElementById("patient-name").value.trim();
      const patientAge = document.getElementById("patient-age").value.trim();
      const patientSex = document.getElementById("patient-sex").value;

      const resFile = document.getElementById("res-file");
      const resSeverity = document.getElementById("res-severity");
      const resultBox = document.getElementById("result");

      if (!fileInput.files.length) {
        alert("Please select a file!");
        return;
      }

      const formData = new FormData();
      formData.append("file", fileInput.files[0]);
      formData.append("name", patientName || "Unknown");
      formData.append("age", patientAge || "N/A");
      formData.append("sex", patientSex || "N/A");

      try {
        const response = await fetch(`${API_BASE}/upload`, {
          method: "POST",
          body: formData,
        });

        if (!response.ok) {
          const text = await response.text();
          throw new Error(`Upload failed: ${text}`);
        }

        const data = await response.json();

        resultBox.style.display = "block";
        resFile.textContent = data.file_name ?? "N/A";
        resSeverity.textContent =
          data.severity_score !== undefined
            ? data.severity_score.toFixed(4)
            : "N/A";

        // Reset form
        uploadForm.reset();
      } catch (err) {
        console.error("Upload failed:", err);
        resultBox.style.display = "block";
        resFile.textContent = "Error";
        resSeverity.textContent = "Error";
      }
    });
  }

  // ---------------- CASES PAGE ----------------
  const casesBody = document.getElementById("cases-body");
  if (casesBody) {
    fetch(`${API_BASE}/cases`)
      .then((res) => res.json())
      .then((data) => {
        if (!data.length) {
          casesBody.innerHTML = `<tr><td colspan="5">No cases found</td></tr>`;
          return;
        }
        casesBody.innerHTML = data
          .map(
            (caseItem) => `
          <tr>
            <td>${caseItem.id}</td>
            <td>${caseItem.file_name ?? "N/A"}</td>
            <td>
              ${caseItem.patient_name ?? "Unknown"} 
              (${caseItem.patient_age ?? "?"} / ${caseItem.patient_sex ?? "?"})
            </td>
            <td>${
              caseItem.severity_score !== null &&
              caseItem.severity_score !== undefined
                ? caseItem.severity_score.toFixed(4)
                : "N/A"
            }</td>
            <td>${
              caseItem.timestamp
                ? new Date(caseItem.timestamp).toLocaleString()
                : "N/A"
            }</td>
          </tr>
        `
          )
          .join("");
      })
      .catch((err) => {
        console.error("Error fetching cases:", err);
        casesBody.innerHTML = `<tr><td colspan="5" style="color:red;">Failed to load cases</td></tr>`;
      });
  }

  // ---------------- DASHBOARD PAGE ----------------
  const totalCasesEl = document.getElementById("total-cases");
  const highSeverityEl = document.getElementById("high-severity");
  const recentUploadsEl = document.getElementById("recent-uploads");
  const recentCasesBody = document.getElementById("recent-cases-body");

  if (totalCasesEl && highSeverityEl && recentUploadsEl && recentCasesBody) {
    fetch(`${API_BASE}/cases`)
      .then((res) => res.json())
      .then((data) => {
        totalCasesEl.textContent = data.length;

        const highSeverityCount = data.filter(
          (c) => c.severity_score !== null && c.severity_score >= 0.7
        ).length;
        highSeverityEl.textContent = highSeverityCount;

        // Recent uploads (last 5 by timestamp)
        const sorted = data
          .sort((a, b) => new Date(b.timestamp) - new Date(a.timestamp))
          .slice(0, 5);

        recentUploadsEl.textContent = sorted.length;

        recentCasesBody.innerHTML = sorted
          .map(
            (c) => `
          <tr>
            <td>${c.file_name ?? "N/A"}</td>
            <td>${
              c.severity_score !== null && c.severity_score !== undefined
                ? c.severity_score.toFixed(4)
                : "N/A"
            }</td>
            <td>${
              c.timestamp ? new Date(c.timestamp).toLocaleString() : "N/A"
            }</td>
          </tr>
        `
          )
          .join("");
      })
      .catch((err) => {
        console.error("Error loading dashboard:", err);
        totalCasesEl.textContent = "Err";
        highSeverityEl.textContent = "Err";
        recentUploadsEl.textContent = "Err";
        recentCasesBody.innerHTML =`<tr><td colspan="3" style="color:red;">Failed to load</td></tr>`;
      });
  }
});