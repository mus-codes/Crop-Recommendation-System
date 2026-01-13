document.addEventListener("DOMContentLoaded", () => {
    const cropForm = document.getElementById("cropForm");
    const resultDiv = document.getElementById("result");

    const basicFields = document.getElementById("basicFields");
    const advancedFields = document.getElementById("advancedFields");

    const modeBtns = document.querySelectorAll(".mode-btn");

    // Toggle modes
    modeBtns.forEach(btn => {
        btn.addEventListener("click", () => {
            modeBtns.forEach(b => b.classList.remove("active"));
            btn.classList.add("active");
            if (btn.dataset.mode === "basic") {
                basicFields.style.display = "block";
                advancedFields.style.display = "none";
            } else {
                basicFields.style.display = "none";
                advancedFields.style.display = "block";
            }
        });
    });

    // Form submission
    cropForm.addEventListener("submit", async (e) => {
        e.preventDefault();

        const activeMode = document.querySelector(".mode-btn.active").dataset.mode;
        let payload = { mode: activeMode };

        if (activeMode === "basic") {
            payload.city = document.getElementById("city").value;
            payload.soil_type = document.getElementById("soil_type").value;
        } else {
            payload.city = document.getElementById("adv_city").value;
            payload.N = document.getElementById("N").value;
            payload.P = document.getElementById("P").value;
            payload.K = document.getElementById("K").value;
            payload.ph = document.getElementById("ph").value;
        }

        try {
            const response = await fetch("http://127.0.0.1:5000/predict", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload)
            });

            const data = await response.json();

            if (data.error) {
                resultDiv.innerHTML = `<p style="color:red;">${data.error}</p>`;
            } else {
                let cropsHtml = data.top_crops.map(c => `<li>${c.crop} - ${c.probability}%</li>`).join("");
                resultDiv.innerHTML = `
                    <h3>Top 3 Recommended Crops:</h3>
                    <ul>${cropsHtml}</ul>
                    <p>Weather: Temp ${data.weather.temperature}°C, Humidity ${data.weather.humidity}%, Rainfall ${data.weather.rainfall}mm</p>
                `;
            }

        } catch (err) {
            resultDiv.innerHTML = `<p style="color:red;">Error connecting to backend</p>`;
            console.error(err);
        }
    });
});
