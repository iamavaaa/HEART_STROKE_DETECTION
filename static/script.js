function openTab(tabName) {
    const contents = document.querySelectorAll('.tab-content');
    const buttons = document.querySelectorAll('.tab-btn');

    contents.forEach(content => content.classList.remove('active'));
    buttons.forEach(btn => btn.classList.remove('active'));

    document.getElementById(tabName).classList.add('active');
    event.currentTarget.classList.add('active');
}

// Helper to handle form submission
async function handleSubmission(event, endpoint, resultId) {
    event.preventDefault();
    const form = event.target;
    const formData = new FormData(form);
    const data = Object.fromEntries(formData.entries());
    const resultBox = document.getElementById(resultId);

    // Show loading state
    resultBox.classList.remove('hidden');
    resultBox.innerHTML = '<p>Analyzing data...</p>';
    resultBox.className = 'result-box';

    // Convert numeric fields from string to number
    for (let key in data) {
        if (!isNaN(data[key]) && data[key] !== '') {
            data[key] = parseFloat(data[key]);
        }
    }

    try {
        const response = await fetch(endpoint, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });

        if (!response.ok) {
            const errorText = await response.text();
            throw new Error(`Server Error (${response.status}): ${errorText}`);
        }

        const result = await response.json();
        displayResult(result, resultId);

    } catch (error) {
        console.error("Submission Error:", error);
        resultBox.innerHTML = `<p style="color:red">Error: ${error.message}</p>`;
    }
}

function displayResult(result, resultId) {
    const resultBox = document.getElementById(resultId);
    const risk = result.risk_score;
    const recs = result.recommendations;

    const riskClass = risk > 50 ? 'high-risk' : 'low-risk';
    const riskColor = risk > 50 ? '#dc3545' : '#28a745';

    resultBox.className = `result-box ${riskClass}`;

    let html = `
        <div class="result-header">
            <span>Risk Assessment</span>
            <span class="risk-score" style="color:${riskColor}">${risk}%</span>
        </div>
        <p>${risk > 50 ? 'High probability detected.' : 'Low probability detected.'}</p>
        <hr>
        <h4>Preventative Recommendations:</h4>
        <ul class="recommendations">
            ${recs.map(rec => `<li>${rec}</li>`).join('')}
        </ul>
    `;

    resultBox.innerHTML = html;
}

// Attach event listeners
document.getElementById('heart-form').addEventListener('submit', (e) => handleSubmission(e, '/predict_heart', 'heart-result'));
document.getElementById('stroke-form').addEventListener('submit', (e) => handleSubmission(e, '/predict_stroke', 'stroke-result'));
