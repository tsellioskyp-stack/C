document.addEventListener("DOMContentLoaded", function () {
    // Button on index.html
    let factButton = document.getElementById("fact-button");
    let factText = document.getElementById("fact-text");

    if (factButton && factText) {
        let facts = [
            "Almonds are actually seeds inside a fruit, not true nuts!",
            "Honeybees are essential for pollinating almond blossoms every February.",
            "California produces about 80% of the world's almonds.",
            "Almond trees can live and produce nuts for 20 to 25 years."
        ];
        let index = 0;

        factButton.addEventListener("click", function () {
            factText.textContent = facts[index];
            index = (index + 1) % facts.length;
        });
    }

    // Form on harvest.html
    let harvestForm = document.getElementById("harvest-form");
    let estimateOutput = document.getElementById("estimate-output");

    if (harvestForm && estimateOutput) {
        harvestForm.addEventListener("submit", function (event) {
            event.preventDefault();
            let trees = document.getElementById("tree-count").value;
            let pounds = trees * 30;
            estimateOutput.textContent = "Estimated harvest: about " + pounds + " pounds of almonds per year.";
        });
    }
});
