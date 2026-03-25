const API_URL = '/api/countries/';

async function fetchCountries() {
    const statusDiv = document.getElementById('status');
    const resultsDiv = document.getElementById('results');

    statusDiv.textContent = 'Loading countries... Please wait';
    resultsDiv.innerHTML = '';

    try {
        const response = await fetch(API_URL);

        if (!response.ok) {
            throw new Error(`HTTP error! Status: ${response.status}`);
        }

        const result = await response.json();
        const countries = result.success ? result.data : result;

        statusDiv.textContent = `✅ Successfully loaded ${countries.length} countries`;

        countries.forEach(country => {
            const name = country.name?.common || 'Unknown';
            const capital = country.capital ? country.capital[0] : 'No capital';
            const region = country.region || 'N/A';
            const population = country.population ? country.population.toLocaleString() : 'N/A';

            // Flag URL (prefer png for better compatibility)
            const flagUrl = country.flags?.png || country.flags?.svg || '';

            const card = document.createElement('div');
            card.className = 'country-card';
            card.innerHTML = `
                ${flagUrl ? `<img src="${flagUrl}" alt="${name} flag" style="width:100%; height:120px; object-fit:cover; border-radius:6px; margin-bottom:10px;">` : ''}
                <div class="country-name">${name}</div>
                <p><strong>Capital:</strong> ${capital}</p>
                <p><strong>Region:</strong> ${region}</p>
                <p><strong>Population:</strong> ${population}</p>
            `;
            resultsDiv.appendChild(card);
        });

    } catch (error) {
        statusDiv.textContent = `❌ Error: ${error.message}`;
        console.error('Fetch error:', error);
    }
}