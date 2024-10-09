document.getElementById('crop-form').addEventListener('submit', async function(event) {
    event.preventDefault();

    const crop = document.getElementById('crop').value;
    const resultDiv = document.getElementById('result');

    // Send request to the backend
    const response = await fetch('/predict', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ crop: crop })
    });

    if (response.ok) {
        const data = await response.json();

        resultDiv.innerHTML = `
            <strong>Soil Type:</strong> ${data.soil}<br>
            <strong>Locations:</strong> ${data.locations.join(', ')}<br>
            <strong>Temperature Range:</strong> ${data.temperature}<br>
            <strong>Optimal Season:</strong> ${data.season}`;

        // Show the result card with animation
        resultDiv.classList.add('show');
    } else {
        resultDiv.innerHTML = `<strong>Error:</strong> Crop not found!`;
        resultDiv.classList.add('show');
    }
});
