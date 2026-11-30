// Click a screenshot to see it full size. Without this script the link just opens the image.
const viewer = document.createElement("dialog");
viewer.className = "viewer";
viewer.innerHTML = '<form method="dialog"><button>Close</button></form><img alt="">';
document.body.append(viewer);
const big = viewer.querySelector("img");

for (const link of document.querySelectorAll("a.zoom")) {
  link.addEventListener("click", event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey) return;
    event.preventDefault();
    const small = link.querySelector("img");
    big.src = link.href;
    big.alt = small.alt;
    big.width = small.getAttribute("width");
    big.height = small.getAttribute("height");
    viewer.setAttribute("aria-label", small.alt);
    viewer.showModal();
    viewer.scrollTo(0, 0);
  });
}
// A click anywhere but the Close button (picture or backdrop) closes it too.
viewer.addEventListener("click", () => viewer.close());
