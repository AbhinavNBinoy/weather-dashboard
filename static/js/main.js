const searchForm = document.querySelector(".search-form");

if (searchForm) {
    searchForm.addEventListener("submit", function () {
        const button = searchForm.querySelector("button");
        button.textContent = "Searching...";
        button.disabled = true;
    });
}