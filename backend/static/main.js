let lastUpload = null;

const uploadForm = document.getElementById("uploadForm");
const uploadResult = document.getElementById("uploadResult");
const generateBtn = document.getElementById("generateBtn");
const generateResult = document.getElementById("generateResult");
const runBtn = document.getElementById("runBtn");
const runResult = document.getElementById("runResult");

uploadForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fileInput = document.getElementById("fileInput");
    if (!fileInput.files.length) return;

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    uploadResult.textContent = "Uploading...";
    generateResult.textContent = "";
    runResult.textContent = "";

    try {
        const res = await fetch("/upload", {
            method: "POST",
            body: formData
        });
        const data = await res.json();
        lastUpload = data;
        uploadResult.textContent = JSON.stringify(data, null, 2);
        generateBtn.disabled = false;
    } catch (err) {
        uploadResult.textContent = "Error: " + err;
    }
});

generateBtn.addEventListener("click", async () => {
    if (!lastUpload) return;
    generateResult.textContent = "Generating Selenium tests (template + Cursor-style backend)...";
    runResult.textContent = "";

    try {
        const res = await fetch("/generate/from-upload", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ path: lastUpload.path })
        });
        const data = await res.json();
        generateResult.textContent = JSON.stringify(data, null, 2);
        runBtn.disabled = false;
    } catch (err) {
        generateResult.textContent = "Error: " + err;
    }
});

runBtn.addEventListener("click", async () => {
    runResult.textContent = "Running pytest on generated Selenium tests...";
    try {
        const res = await fetch("/run-tests", { method: "POST" });
        const data = await res.json();
        runResult.textContent = JSON.stringify(data, null, 2);
    } catch (err) {
        runResult.textContent = "Error: " + err;
    }
});
