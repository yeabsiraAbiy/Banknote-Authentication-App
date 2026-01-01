document.getElementById("predictionForm").addEventListener("submit", async function(e) {
    e.preventDefault();

    // Gather input values
    const variance = parseFloat(document.getElementById("variance").value);
    const skewness = parseFloat(document.getElementById("skewness").value);
    const curtosis = parseFloat(document.getElementById("curtosis").value);
    const entropy = parseFloat(document.getElementById("entropy").value);
    const model = document.getElementById("model").value;

    // Make API call to FastAPI backend
    try {
        const response = await fetch(`/predict`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                variance,
                skewness,
                curtosis,
                entropy,
                model
            })
        });

        const data = await response.json();

        // Show result
        document.getElementById("result").textContent = 
            `Prediction: ${data.prediction}`;
    } catch (error) {
        document.getElementById("result").textContent = "Error: Could not get prediction.";
        console.error(error);
    }
});
