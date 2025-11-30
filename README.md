# Smart Task Analyzer  
A lightweight intelligent task-prioritization system built with Python (FastAPI) and a modern frontend.

---

## Overview

Smart Task Analyzer helps users determine which tasks they should work on first by calculating a weighted priority score based on:

- **Urgency** – how soon the task is due  
- **Importance** – user-specified, from 1–10  
- **Effort** – estimated hours required  
- **Dependencies** – tasks blocked by this task  

Users can add tasks manually, paste JSON input, choose prioritization strategies, and view sorted results with explanations.

---

## Features

### Backend (Pure Python + FastAPI)
- Intelligent task-scoring engine  
- Circular dependency detection  
- Multiple scoring strategies:
  - Smart Balance  
  - Fastest Wins  
  - High Impact  
  - Deadline Driven  
- Clean JSON API responses  
- CORS-enabled for frontend  
- Endpoints:
  - `POST /api/tasks/analyze/`
  - `GET /api/tasks/suggest/`

### Frontend
- Clean, responsive UI  
- Add tasks via form  
- JSON paste support  
- Color-coded priority output  
- Strategy selection  
- Live task preview  
- Robust JSON sanitization  

---

## Project Structure

```
task-analyzer/
├── backend/
│ ├── main.py
│ ├── scoring.py
│ ├── tests.py
│ ├── requirements.txt
│ └── sample_tasks.json
└── frontend/
├── index.html
├── styles.css
└── script.js
```

---

## Installation & Setup

### 1. Install Python dependencies

```bash
cd backend
python -m pip install -r requirements.txt
```

## 2. Start Backend Server

```bash
python -m uvicorn main:app --reload
```
The backend runs at:
http://127.0.0.1:8000

## 3. Run the Frontend

```bash
frontend/index.html
```

---

# API Documentation

## POST /api/tasks/analyze/?strategy=Smart Balance

Analyzes and scores tasks.

### Request Body (JSON array)

```json
[
  {
    "id": "t1",
    "title": "Fix login issue",
    "due_date": "2025-12-01",
    "estimated_hours": 3,
    "importance": 7,
    "dependencies": []
  }
]

```

### Example Response

```json
{
  "has_cycle": false,
  "results": [
    {
      "task": { ... },
      "score": 82.5,
      "explanation": [
        "Due soon (2 days)",
        "Importance 7/10",
        "Quick win task"
      ]
    }
  ]
}
```
## GET /api/tasks/suggest/?top=3&strategy=Smart Balance

Returns top N tasks with explanations.

---

# Scoring Algorithm (Explanation)

The Smart Task Analyzer uses a multi-factor scoring system based on urgency, importance, effort, and dependency impact.  
Each factor produces a score between 0 and 100, and the final priority score is a weighted combination of these values.

---

## Urgency

Urgency represents how soon the task is due.

- Overdue tasks receive the highest urgency score.  
- Tasks due within a few days receive high urgency.  
- Tasks due later receive progressively lower urgency scores.  

---

## Importance

Maps a 1–10 rating into a 0–100 importance value.  
The **High Impact** strategy gives this factor the most weight.

---

## Effort

Rewards quick wins.

- Lower-effort tasks receive higher scores.  
- High-effort tasks receive lower scores.  

---

## Dependency Impact

Measures how many other tasks depend on the current task.

- A task that blocks multiple tasks gets a high dependency score.  
- Circular dependencies are detected and flagged.  

---

## Supported Strategies

- Fastest Wins  
- High Impact  
- Deadline Driven  
- Smart Balance  

Each task includes a human-readable explanation describing how its score was derived.

---

## Running Tests

```bash
python -m unittest tests.py
```
---

## Future Improvements

- Visual dependency graph  
- Export prioritized tasks to CSV or PDF  
- User accounts and saved preferences  
- Machine learning–based dynamic weighting  

---

## 👨‍💻 Author

**Rohit Raparthi**  
📧 [rohit.raparthi2003@gmail.com](mailto:rohit.raparthi2003@gmail.com)  
💼 [LinkedIn](https://www.linkedin.com/in/rohit-raparthi/) / [GitHub](https://github.com/RohitRaparthi/)