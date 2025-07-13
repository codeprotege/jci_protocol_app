document.getElementById('arrange-button').addEventListener('click', async () => {
    const fileInput = document.getElementById('file-upload');
    const manualInput = document.getElementById('manual-input');
    let attendees = [];

    if (fileInput.files.length > 0) {
        const file = fileInput.files[0];
        const text = await file.text();
        if (file.name.endsWith('.csv')) {
            attendees = parseCsv(text);
        } else if (file.name.endsWith('.json')) {
            attendees = JSON.parse(text);
        }
    } else if (manualInput.value.trim() !== '') {
        // Assuming manual input is in a simple format, e.g., Name,Title,Organization per line
        attendees = parseCsv(manualInput.value);
    }

    if (attendees.length > 0) {
        fetch('/arrange', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ attendees: attendees }),
        })
        .then(response => response.json())
        .then(seating => {
            displaySeating(seating);
        })
        .catch(error => {
            console.error('Error:', error);
            alert('An error occurred while arranging seating.');
        });
    } else {
        alert('Please upload a file or enter attendee data.');
    }
});

function parseCsv(data) {
    const lines = data.split('\n').filter(line => line.trim() !== '');
    const headers = lines[0].split(',').map(header => header.trim().toLowerCase());
    return lines.slice(1).map(line => {
        const values = line.split(',').map(value => value.trim());
        let entry = {};
        headers.forEach((header, i) => {
            entry[header] = values[i];
        });
        return entry;
    });
}

function displaySeating(seating) {
    const display = document.getElementById('seating-display');
    display.innerHTML = ''; // Clear previous results

    Object.entries(seating).forEach(([position, attendee]) => {
        const block = document.createElement('div');
        block.className = 'seating-block';
        block.innerHTML = `
            <div class="position">Seat ${position}</div>
            <div class="name">${attendee.name}</div>
            <div class="title">${attendee.title || ''}</div>
        `;
        display.appendChild(block);
    });
}
