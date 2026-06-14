document.addEventListener("DOMContentLoaded", () => {
    const elements = document.querySelectorAll(".animate-show");

    elements.forEach((el, index) => {
        setTimeout(() => {
            el.classList.remove("opacity-0", "translate-y-8");
            el.classList.add("opacity-100", "translate-y-0");
        }, index * 200);
    });
});