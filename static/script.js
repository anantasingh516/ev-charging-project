document.addEventListener('DOMContentLoaded', () => {
    fetch('/api/stations')
        .then(response => response.json())
        .then(data => {
            const container = document.getElementById('station-container');
            container.innerHTML = ''; 
            
            data.forEach(station => {
                const div = document.createElement('div');
                div.className = 'card';
                
                // If available, show Book button; otherwise show Disabled
                let btnHtml = station.status === 'Available' 
                    ? `<button onclick="bookStation(${station.port_id})">Book Now</button>` 
                    : `<button disabled>Occupied</button>`;

                div.innerHTML = `
                    <h3>Port: ${station.port_id}</h3>
                    <p>Location: ${station.location}</p>
                    <p>Status: <span class="${station.status.toLowerCase()}">${station.status}</span></p>
                    ${btnHtml}
                `;
                container.appendChild(div);
            });
        });
});

// Add this function at the bottom of the same file
function bookStation(portId) {
    fetch('/api/book', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ port_id: portId })
    })
    .then(response => response.json())
    .then(data => {
        alert(data.message);
        location.reload(); // Refreshes page to show new status
    });
}