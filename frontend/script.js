let tasks = [];


function addTask() {
    const title = document.getElementById("title").value.trim();
    const due = document.getElementById("due").value;
    const hours = parseFloat(document.getElementById("hours").value);
    const imp = parseInt(document.getElementById("importance").value);
    const deps = document.getElementById("deps").value.split(",").map(d => d.trim()).filter(Boolean);

    if (!title) return alert("Title is required!");
    if (!imp || imp < 1 || imp > 10) return alert("Importance must be 1–10!");

    const task = {
        id: "t" + (tasks.length + 1),
        title,
        due_date: due || null,
        estimated_hours: hours || 1,
        importance: imp,
        dependencies: deps
    };

    tasks.push(task);
    displayTaskList();
}


function displayTaskList() {
    const list = document.getElementById("taskList");
    list.innerHTML = "";

    tasks.forEach(t => {
        const div = document.createElement("div");
        div.className = "task-list-item";
        div.innerHTML = `
            <strong>${t.title}</strong> — Due: ${t.due_date || "N/A"} — Imp: ${t.importance}
        `;
        list.appendChild(div);
    });
}

async function analyzeTasks() {
    const status = document.getElementById("statusMessage");
    status.textContent = "";

    let allTasks = [...tasks];

    let raw = document.getElementById("taskInput").value.trim();

    if (raw) {
        raw = raw.replace(/[\u200B-\u200D\uFEFF]/g, "").trim();

        try {
            const parsed = JSON.parse(raw);
            if (Array.isArray(parsed)) allTasks = allTasks.concat(parsed);
        } catch {
            status.textContent = "Invalid JSON format!";
            return;
        }
    }

    if (allTasks.length === 0) {
        alert("Please add tasks first!");
        return;
    }

    const strategy = document.getElementById("strategy").value;

    status.textContent = "Analyzing...";

    try {
        const res = await fetch("http://127.0.0.1:8000/api/tasks/analyze/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(allTasks)
        });

        const data = await res.json();

        status.textContent = "";
        displayResults(data.results);

    } catch (err) {
        status.textContent = "Error contacting backend!";
        console.error(err);
    }
}

function displayResults(results) {
    const container = document.getElementById("results");
    container.innerHTML = "";

    results.forEach(r => {
        const color =
            r.score >= 70 ? "high" :
            r.score >= 40 ? "med" : "low";

        const div = document.createElement("div");
        div.className = `task-card ${color}`;
        div.innerHTML = `
            <h3>${r.task.title}</h3>
            <p><strong>Score:</strong> ${r.score}</p>
            <p><strong>Due:</strong> ${r.task.due_date || "None"}</p>
            <p><strong>Importance:</strong> ${r.task.importance}</p>
            <p><strong>Effort:</strong> ${r.task.estimated_hours} hours</p>
            <p><strong>Why:</strong> ${r.explanation.join(", ")}</p>
        `;
        container.appendChild(div);
    });
}
