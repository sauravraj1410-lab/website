// Live Preview Before Upload
const input = document.getElementById('imageInput');
const preview = document.getElementById('preview');

if (input && preview) {
  input.addEventListener('change', () => {
    preview.innerHTML = '';
    Array.from(input.files).forEach(file => {
      const reader = new FileReader();
      reader.onload = e => {
        const img = document.createElement('img');
        img.src = e.target.result;
        preview.appendChild(img);
      };
      reader.readAsDataURL(file);
    });
  });
}

// Sharing (Image URL or copy to clipboard fallback)
function shareImage(url) {
  if (navigator.share) {
    navigator.share({
      title: "Shared Image",
      text: "Check out this image!",
      url: url,
    }).catch(err => console.log("Share canceled:", err));
  } else {
    navigator.clipboard.writeText(url);
    alert("Sharing not supported. Image URL copied:\n\n" + url);
  }
}

document.querySelectorAll('.share-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    shareImage(btn.getAttribute('data-url'));
  });
});
