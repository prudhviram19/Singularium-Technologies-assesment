let tasks = [];

// Add a task to the list
function addTask() {
    const title = document.getElementById("title").value;
    const due = document.getElementById("dueDate").value;
    const hours = parseInt(document.getElementById("hours").value);
    const importance = parseInt(document.getElementById("importance").value);
    const deps = document.getElementById("dependencies").value;

    if (!title || !due || !hours || !importance) {
        alert("Please fill all required fields.");
        return;
    }

    const task = {
        title,
        due_date: due,
        estimated_hours: hours,
        importance,
        dependencies: deps ? deps.split(",").map(Number) : []
    };

    tasks.push(task);
    alert("Task added!");
}

// Analyze (send to backend)
async function analyze() {
    let payload = tasks;

    const bulk = document.getElementById("bulkInput").value;
    if (bulk.trim().length > 0) {
        try {
            payload = JSON.parse(bulk);
        } catch (err) {
            alert("Invalid JSON!");
            return;
        }
    }

    const res = await fetch("http://127.0.0.1:8000/api/tasks/analyze/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
    });

    const data = await res.json();

    displayResults(data);
}

// Display results
function displayResults(list) {
    const container = document.getElementById("results");
    container.innerHTML = "";

    list.forEach(task => {
        const div = document.createElement("div");
        div.className = "task-card " + priorityColor(task.score);

        div.innerHTML = `
            <h3>${task.title}</h3>
            <p><strong>Due:</strong> ${task.due_date}</p>
            <p><strong>Importance:</strong> ${task.importance}</p>
            <p><strong>Effort:</strong> ${task.estimated_hours} hrs</p>
            <p><strong>Score:</strong> ${task.score}</p>
            <h4>Why?</h4>
            <ul>${task.explanations.map(e => `<li>${e}</li>`).join("")}</ul>
        `;

        container.appendChild(div);
    });
}

// Visual indicator
function priorityColor(score) {
    if (score >= 100) return "priority-high";
    if (score >= 60) return "priority-medium";
    return "priority-low";
}
