const res = await fetch("data/news.json");
const posts = await res.json();
const container = document.querySelector("#news_section");

for (const post of posts) {
  const article = document.createElement("article");
  article.innerHTML = `
    <img src="${post.image}">
    <p>${escapeHtml(post.text).replace(/\n/g, "<br>")}</p>
    <time datetime="${post.date}">${new Date(post.date).toLocaleDateString()}</time>
    <a href="${post.url}" target="_blank" rel="noopener">View on Telegram</a>
  `;
  container.appendChild(article);
}

function escapeHtml(str) {
  return str.replace(/[&<>"']/g, (c) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  }[c]));
}
