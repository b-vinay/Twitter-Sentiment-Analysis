document.addEventListener("DOMContentLoaded", async () => {
    // Initial Load
    fetchData();

    // Start Polling
    setInterval(fetchData, 5000);

    async function fetchData() {
        try {
            const response = await fetch('sentiment_data.json?t=' + Date.now());
            const data = await response.json();
            
            updateDashboard(data);
            
        } catch (error) {
            console.error("Error loading sentiment data:", error);
        }
    }

    function updateDashboard(data) {
        updateStats(data.distribution);
        renderPieChart(data.distribution);
        renderBarChart(data.distribution);
        renderTimelineChart(data.timeline);
        renderTweetFeed(data.sample_tweets);
        renderHashtags(data.trending_hashtags || []);
        renderMiniFeed('top-positive-container', data.top_positive || [], 'pos');
        renderMiniFeed('top-negative-container', data.top_negative || [], 'neg');
        renderWordCloud(data.keywords || []);
        updateMetrics(data.metadata.metrics || {});
    }

    // Setup filter listener
    document.getElementById('sentiment-filter').addEventListener('change', () => {
        fetchData(); // Simplest way is to refetch and filter locally
    });

    // Setup export listener
    document.getElementById('export-btn').addEventListener('click', () => {
        window.location.href = '/api/export-csv';
    });

    // Setup input listener
    document.getElementById('analyze-btn').addEventListener('click', async () => {
        const input = document.getElementById('tweet-input');
        const text = input.value.trim();
        if (!text) return;

        try {
            const btn = document.getElementById('analyze-btn');
            const ogText = btn.textContent;
            btn.textContent = "...";
            btn.disabled = true;

            const res = await fetch('/api/analyze', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({text: text})
            });

            if (res.ok) {
                const result = await res.json();
                updateDashboard(result.new_data);
                input.value = "";
            }

            btn.textContent = ogText;
            btn.disabled = false;
        } catch (e) {
            console.error(e);
            document.getElementById('analyze-btn').disabled = false;
        }
    });

    document.getElementById('tweet-input').addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            document.getElementById('analyze-btn').click();
        }
    });
});

function updateStats(dist) {
    const total = dist.Positive + dist.Negative + dist.Neutral;
    if (total === 0) return;
    
    document.getElementById('stat-positive').textContent = ((dist.Positive / total) * 100).toFixed(1) + '%';
    document.getElementById('stat-neutral').textContent = ((dist.Neutral / total) * 100).toFixed(1) + '%';
    document.getElementById('stat-negative').textContent = ((dist.Negative / total) * 100).toFixed(1) + '%';
}

function updateMetrics(m) {
    if (!m.accuracy) return;
    document.getElementById('metric-accuracy').textContent = (m.accuracy * 100).toFixed(1) + '%';
    document.getElementById('metric-precision').textContent = (m.precision * 100).toFixed(1) + '%';
    document.getElementById('metric-recall').textContent = (m.recall * 100).toFixed(1) + '%';
    document.getElementById('metric-f1').textContent = (m.f1_score * 100).toFixed(1) + '%';
}

function renderPieChart(dist) {
    const data = [{
        values: [dist.Positive, dist.Neutral, dist.Negative],
        labels: ['Positive', 'Neutral', 'Negative'],
        type: 'pie',
        hole: 0.6,
        marker: {
            colors: ['#10b981', '#3b82f6', '#ef4444'],
            line: { color: '#050505', width: 2 }
        },
        textinfo: 'percent',
        hoverinfo: 'label+value',
        textfont: { family: "'Space Grotesk', sans-serif", color: '#fff' }
    }];

    const layout = {
        paper_bgcolor: 'transparent',
        plot_bgcolor: 'transparent',
        showlegend: true,
        legend: { font: { color: '#94a3b8' } },
        margin: { t: 20, b: 20, l: 20, r: 20 },
        annotations: [{
            font: { size: 14, color: '#f8fafc', family: "'Space Grotesk', sans-serif" },
            showarrow: false,
            text: 'Global',
            x: 0.5,
            y: 0.5
        }]
    };

    Plotly.newPlot('pie-chart', data, layout, {displayModeBar: false, responsive: true});
}

function renderBarChart(dist) {
    const data = [{
        x: ['Positive', 'Neutral', 'Negative'],
        y: [dist.Positive, dist.Neutral, dist.Negative],
        type: 'bar',
        marker: {
            color: ['#10b981', '#3b82f6', '#ef4444'],
            line: { color: '#050505', width: 1 }
        }
    }];

    const layout = {
        paper_bgcolor: 'transparent',
        plot_bgcolor: 'transparent',
        font: { color: '#94a3b8', family: "'Space Grotesk', sans-serif" },
        margin: { t: 20, b: 40, l: 40, r: 20 },
        xaxis: { showgrid: false },
        yaxis: { gridcolor: 'rgba(255,255,255,0.05)' }
    };

    Plotly.newPlot('bar-chart', data, layout, {displayModeBar: false, responsive: true});
}

function renderTimelineChart(timeline) {
    if (!timeline || timeline.length === 0) return;
    const xData = timeline.map(t => t.hour);
    const yData = timeline.map(t => t.avg_polarity);

    const trace = {
        x: xData,
        y: yData,
        type: 'scatter',
        mode: 'lines+markers',
        line: { color: '#3b82f6', width: 3, shape: 'spline' },
        marker: { size: 6, color: '#10b981' },
        fill: 'tozeroy',
        fillcolor: 'rgba(59, 130, 246, 0.05)'
    };

    const layout = {
        paper_bgcolor: 'transparent',
        plot_bgcolor: 'transparent',
        font: { family: "'Space Grotesk', sans-serif", color: '#94a3b8' },
        margin: { t: 20, b: 40, l: 40, r: 20 },
        xaxis: { showgrid: false },
        yaxis: { gridcolor: 'rgba(255,255,255,0.05)', range: [-1, 1] }
    };

    Plotly.newPlot('timeline-chart', [trace], layout, {displayModeBar: false, responsive: true});
}

function renderTweetFeed(tweets) {
    const container = document.getElementById('feed-container');
    const filter = document.getElementById('sentiment-filter').value;
    container.innerHTML = ''; 
    
    tweets.forEach(tweet => {
        if (filter !== 'all' && tweet.label.toLowerCase() !== filter) return;

        const div = document.createElement('div');
        div.className = 'tweet-box';
        let badgeClass = tweet.label.toLowerCase();
        div.innerHTML = `
            <div class="tweet-text">"${tweet.original}"</div>
            <div class="tweet-badge ${badgeClass}">${tweet.label}</div>
        `;
        container.appendChild(div);
    });
}

function renderWordCloud(keywords) {
    const container = document.getElementById('word-cloud');
    container.innerHTML = '';
    
    if (keywords.length === 0) {
        container.innerHTML = '<p style="color: #475569">Collecting keywords...</p>';
        return;
    }

    keywords.forEach(k => {
        const span = document.createElement('span');
        span.className = 'word-item';
        // Map size to font size (10px to 40px)
        const size = Math.min(10 + k.size * 3, 40);
        span.style.fontSize = `${size}px`;
        span.style.opacity = Math.min(0.3 + k.size * 0.1, 1);
        span.textContent = k.text;
        container.appendChild(span);
    });
}

function renderHashtags(hashtags) {
    const container = document.getElementById('hashtags-container');
    container.innerHTML = '';
    hashtags.forEach(h => {
        const span = document.createElement('span');
        span.className = 'tag-item';
        span.innerHTML = `#${h.tag} <span class="tag-count">${h.count}</span>`;
        container.appendChild(span);
    });
}

function renderMiniFeed(containerId, tweets, type) {
    const container = document.getElementById(containerId);
    container.innerHTML = '';
    tweets.forEach(t => {
        const div = document.createElement('div');
        div.className = `mini-tweet ${type}`;
        div.innerHTML = `
            <div class="mini-tweet-text">"${t.original}"</div>
            <div class="mini-tweet-meta">
                <span>Score: ${t.polarity}</span>
            </div>
        `;
        container.appendChild(div);
    });
}

function renderHashtags(hashtags) {
    const container = document.getElementById('hashtags-container');
    container.innerHTML = '';
    hashtags.forEach(h => {
        const span = document.createElement('span');
        span.className = 'tag-item';
        span.innerHTML = `#${h.tag} <span class="tag-count">${h.count}</span>`;
        container.appendChild(span);
    });
}

function renderMiniFeed(containerId, tweets, type) {
    const container = document.getElementById(containerId);
    container.innerHTML = '';
    tweets.forEach(t => {
        const div = document.createElement('div');
        div.className = `mini-tweet ${type}`;
        div.innerHTML = `
            <div class="mini-tweet-text">"${t.original}"</div>
            <div class="mini-tweet-meta">
                <span>Score: ${t.polarity}</span>
            </div>
        `;
        container.appendChild(div);
    });
}
