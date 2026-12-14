
async function loadStatistics() {
    try {
        const response = await fetch("/api/statistics");
        const data = await response.json();

        document.getElementById("total").textContent = data.total;
        document.getElementById("errors").textContent = data.errors;
        document.getElementById("warnings").textContent = data.warnings;

    } catch (error) {
        console.error("Statistics loading failed:", error);
    }
}


async function loadLogs() {
    try {
        const response = await fetch("/api/logs");
        const logs = await response.json();

        const filter = document.getElementById("levelFilter").value;
        const search = document.getElementById("searchInput").value.toLowerCase();

        // Apply severity and search filters
        const filteredLogs = logs.filter(log => {
            const matchesLevel =
                filter === "ALL" || log.level === filter;

            const matchesSearch =
                log.source.toLowerCase().includes(search) ||
                log.message.toLowerCase().includes(search) ||
                log.level.toLowerCase().includes(search);

            return matchesLevel && matchesSearch;
        });

        const table = document.getElementById("logTable");

        if (filteredLogs.length === 0) {
            table.innerHTML =
                '<tr><td colspan="5">No logs found</td></tr>';
        } else {
            table.innerHTML = filteredLogs.map(log => `
                <tr>
                    <td>${log.id}</td>
                    <td>${escapeHTML(log.timestamp)}</td>
                    <td>${escapeHTML(log.source)}</td>
                    <td class="${log.level}">
                        ${escapeHTML(log.level)}
                    </td>
                    <td>${escapeHTML(log.message)}</td>
                </tr>
            `).join("");
        }

        loadStatistics();
        loadErrors();

    } catch (error) {
        console.error("Log loading failed:", error);
    }
}


async function loadErrors() {
    try {
        const response = await fetch("/api/errors");
        const errors = await response.json();

        const container = document.getElementById("errorList");

        if (errors.length === 0) {
            container.innerHTML = "<p>No errors detected.</p>";
            return;
        }

        // Display the latest 10 detected errors
        container.innerHTML = errors.slice(0, 10).map(error => `
            <div class="error-item">
                <strong>${escapeHTML(error.level)}</strong>
                - ${escapeHTML(error.source)}
                <p>${escapeHTML(error.message)}</p>
                <small>${escapeHTML(error.timestamp)}</small>
            </div>
        `).join("");

    } catch (error) {
        console.error("Error loading failed:", error);
    }
}


// Protect dashboard from HTML injection
function escapeHTML(value) {
    return String(value).replace(/[&<>"']/g, character => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[character]);
}


// Initial dashboard loading
loadLogs();

// Refresh dashboard every 5 seconds
setInterval(loadLogs, 5000);
