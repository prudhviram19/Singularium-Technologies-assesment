# Smart Task Analyzer

A Django-based intelligent task prioritization system that scores tasks based on
urgency, importance, effort, and dependencies. Includes a simple frontend for
inputting tasks and visualizing results.

---

## 🚀 Features

- Custom priority scoring algorithm  
- REST API endpoints:
  - `POST /api/tasks/analyze/` → Sort tasks by priority
  - `GET /api/tasks/suggest/` → Get top 3 tasks with explanations  
- HTML/CSS/JS frontend with:
  - Task form
  - Bulk JSON input
  - Live score visualization
- Handles edge cases (overdue tasks, missing data)
- Includes 3 unit tests for scoring

---



