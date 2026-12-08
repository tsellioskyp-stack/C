document.addEventListener("DOMContentLoaded", function () {
    // 1. Random Orchard Fact button on index.html
    const factBtn = document.getElementById("factBtn");
    const factDisplay = document.getElementById("factDisplay");
    if (factBtn && factDisplay) {
        const facts = [
            "Almonds are botanically classified as drupes (stone fruits), closely related to peaches and cherries.",
            "Over 1.5 million honeybee hives are transported to orchards each February to pollinate almond blossoms.",
            "Almond hulls are widely recycled as nutrient-rich feed for dairy cattle, and shells are used as livestock bedding.",
            "A single mature almond tree can produce 30 to 50 pounds of kernels in a single harvest."
        ];
        factBtn.addEventListener("click", function () {
            const randomFact = facts[Math.floor(Math.random() * facts.length)];
            factDisplay.textContent = "Orchard Insight: " + randomFact;
            factDisplay.classList.remove("d-none");
        });
    }

    // 2. Cultivar Table Filter on varieties.html
    const pollinationFilter = document.getElementById("pollinationFilter");
    const varietiesTable = document.getElementById("varietiesTable");
    if (pollinationFilter && varietiesTable) {
        pollinationFilter.addEventListener("change", function () {
            const selected = this.value;
            const rows = varietiesTable.querySelectorAll("tbody tr");
            rows.forEach(function (row) {
                const type = row.getAttribute("data-pollination");
                if (selected === "all" || type === selected) {
                    row.style.display = "";
                } else {
                    row.style.display = "none";
                }
            });
        });
    }

    // 3. Interactive Yield & Revenue Calculator on harvest.html
    const yieldForm = document.getElementById("yieldForm");
    const yieldResult = document.getElementById("yieldResult");
    if (yieldForm && yieldResult) {
        yieldForm.addEventListener("submit", function (event) {
            event.preventDefault();
            const acres = parseFloat(document.getElementById("acreageInput").value) || 0;
            const yieldPerAcre = parseFloat(document.getElementById("treeAgeInput").value) || 0;
            const pricePerLb = parseFloat(document.getElementById("priceInput").value) || 0;

            const totalLbs = acres * yieldPerAcre;
            const grossRevenue = totalLbs * pricePerLb;

            yieldResult.innerHTML =
                "<strong>Estimated Output:</strong> " +
                totalLbs.toLocaleString("en-US") +
                " lbs of kernels &bull; <strong>Gross Revenue:</strong> $" +
                grossRevenue.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
        });
    }
});
