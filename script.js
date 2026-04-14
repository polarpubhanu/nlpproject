function analyze() {
    let text = document.getElementById("text").value;

    let result = "LOW";

    if (text.length > 100) result = "MEDIUM";
    if (text.length > 200) result = "HIGH";

    document.getElementById("output").innerText = "Result: " + result;
}