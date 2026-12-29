function openPlayer(el) {
    const type = el.getAttribute("data-type");
    const target = el.getAttribute("data-target");
    const title = el.getAttribute("data-title");
    const originalUrl = el.getAttribute("data-url");
    const snippet = el.getAttribute("data-snippet") || "";

    const modal = document.getElementById("playerModal");
    const mediaBox = document.getElementById("mediaBox");
    const previewBox = document.getElementById("webPreviewBox");
    const modalTitle = document.getElementById("modalTitle");
    const extLink = document.getElementById("externalLink");

    const oldFrame = document.getElementById("playerFrame");
    if (oldFrame) oldFrame.remove();

    modalTitle.textContent = title;
    extLink.href = originalUrl;

    if (type === "yt") {
        previewBox.style.display = "none";
        const frame = document.createElement("iframe");
        frame.id = "playerFrame";
        frame.className = "video-frame";
        frame.allow = "autoplay; encrypted-media";
        frame.allowFullscreen = true;
        frame.src = "https://www." + "https://youtube.com" + target + "?autoplay=1";
        mediaBox.appendChild(frame);
    } else {
        previewBox.style.display = "flex";
        document.getElementById("previewHeading").textContent = title;
        document.getElementById("previewText").textContent = snippet;
        document.getElementById("previewLaunchBtn").href = originalUrl;
    }

    modal.style.display = "flex";
}

function forceClose() {
    const modal = document.getElementById("playerModal");
    const oldFrame = document.getElementById("playerFrame");
    if (oldFrame) oldFrame.remove();
    modal.style.display = "none";
}

function closePlayer(event) {
    if (event.target.id === "playerModal") {
        forceClose();
    }
}
