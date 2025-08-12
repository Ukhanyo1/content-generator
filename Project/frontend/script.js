async function generateContent() {
  const prompt = document.getElementById("prompt").value;
  const imageFile = document.getElementById("imageUpload").files[0];

  const formData = new FormData();
  formData.append("prompt", prompt);
  if (imageFile) formData.append("image", imageFile);

  const response = await fetch("/generate", {
    method: "POST",
    body: formData,
  });

  const data = await response.json();

  document.getElementById("textOutput").textContent = data.text;
  document.getElementById("codeOutput").textContent = data.code;
  document.getElementById("imageOutput").src = data.image_url;
}

function downloadFile(type) {
  window.location.href = `/download/${type}`;
}
