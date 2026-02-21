function getRecommendation() {
    const gender = document.getElementById("gender").value;
    const season = document.getElementById("season").value;
    const occasion = document.getElementById("occasion").value;

    fetch("http://127.0.0.1:5000/recommend", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            gender: gender,
            season: season,
            occasion: occasion
        })
    })
    .then(response => response.json())
    .then(data => {
        let output = "<h3>Recommended Outfits</h3>";
        
        data.recommendations.forEach(item => {
            output += `<p>${item.category} - ${item.color}</p>`;
        });

        output += "<h3>AI Generated Style</h3>";
        for (let part in data.generated_outfit.outfit) {
            output += `<p>${part}: ${data.generated_outfit.outfit[part]}</p>`;
        }

        document.getElementById("result").innerHTML = output;
    })
    .catch(error => {
        console.error("Error:", error);
    });
}