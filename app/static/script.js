const API_URL = "/resume/shortlist";

document.addEventListener("DOMContentLoaded", () => {
  const submitBtn = document.getElementById("submitBtn");
  const jdInput = document.getElementById("jd");
  const resumesInput = document.getElementById("resumes");
  const topKInput = document.getElementById("top_k");
  const messageDiv = document.getElementById("message");
  const resultsBody = document.getElementById("resultsBody");

  submitBtn.addEventListener("click", async () => {
    const jd = jdInput.value.trim();
    const files = resumesInput.files;
    const topK = topKInput.value || "5";

    if (!jd) {
      alert("Please enter a job description.");
      return;
    }
    if (!files || files.length === 0) {
      alert("Please upload at least one resume file.");
      return;
    }

    const formData = new FormData();
    formData.append("jd_text", jd);
    formData.append("top_k", topK);

    Array.from(files).forEach((file) => {
      formData.append("resume_files", file);
    });

    messageDiv.textContent = "Processing... This may take a few seconds.";
    resultsBody.innerHTML = "";

    try {
      const res = await fetch(API_URL, {
        method: "POST",
        body: formData,
      });

      if (!res.ok) {
        const errText = await res.text();
        messageDiv.textContent = `Error: ${res.status} - ${errText}`;
        return;
      }

      const data = await res.json();
      messageDiv.textContent = `Found ${data.length} shortlisted resumes.`;
      resultsBody.innerHTML = "";

      data.forEach((row) => {
        const tr = document.createElement("tr");
        tr.className = "hover:bg-gray-50";

        tr.innerHTML = `
          <td class="border p-2">${row.file_name}</td>
          <td class="border p-2">${row.score}</td>
          <td class="border p-2">${row.similarity}</td>
          <td class="border p-2">${row.skill_match}</td>
          <td class="border p-2">${row.explanation}</td>
        `;

        resultsBody.appendChild(tr);
      });
    } catch (err) {
      console.error(err);
      messageDiv.textContent = "Request failed. Check console logs.";
    }
  });
});
