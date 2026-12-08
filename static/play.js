const elements = document.querySelectorAll(".typewrite");
const chatcolumn = document.querySelector(".scrollbottom");
const pinbtn = document.querySelectorAll(".pinbtn")

document.addEventListener("DOMContentLoaded", () => {
    const maxScroll = chatcolumn.scrollHeight - chatcolumn.clientHeight;
    chatcolumn.scrollTop = Math.max(0, maxScroll - chatcolumn.clientHeight * 0.35);
})

elements.forEach((p) => {
    const text = p.textContent;

    // If there's no text, skip it to prevent errors
    if (!text) return;

    p.textContent = "";

    let i = 0;
    const timer = setInterval(() => {
        p.textContent += text[i++];
        if (i === text.length) clearInterval(timer);
    }, 50);
});

if (new URLSearchParams(window.location.search).get("scroll") === "bottom") {
    window.scrollTo(0, document.documentElement.scrollHeight)
}