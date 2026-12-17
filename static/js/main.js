const searchForm = document.querySelector(".search-form");

if (searchForm) {
    searchForm.addEventListener("submit", function () {
        const button = searchForm.querySelector("button");
        button.textContent = "Searching...";
        button.disabled = true;
    });
}
const toggleButton = document.querySelector("#unit-toggle");

if (toggleButton) {
    let unit = "C";

    toggleButton.addEventListener("click", function () {
        unit = unit === "C" ? "F" : "C";

        document.querySelectorAll(".temp").forEach(function (element) {
            const celsius = Number(element.dataset.c);
            const value = unit === "C" ? celsius : Math.round(celsius * 9 / 5 + 32);
            element.textContent = value + "°" + unit;
        });

        toggleButton.textContent = unit === "C" ? "Switch to °F" : "Switch to °C";
    });
}