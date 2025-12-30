# Todo App Constitution

## Project: Todo Application (Hakathon II - Phase I)

**Version:** 1.3.0
**Status:** Approved Phase I
**Phase:** II - Deployment Setup

---

## 1. Project Overview

A full-featured todo application with both CLI and web interfaces for task management.

### 1.1 Goals
- Provide simple, intuitive task management
- Support multiple task attributes (due dates, priorities, tags)
- Offer both command-line and web-based interfaces
- Ensure data persistence

### 1.2 Scope - Phase I
- Core task CRUD operations
- Task attributes: title, due date, priority, tags
- Basic search and filtering
- Unit test coverage

---

## 2. Architecture

### 2.1 Components

| Component | Technology | Description |
|-----------|------------|-------------|
| CLI Interface | Python 3.11+ | Command-line todo manager |
| Web Backend | FastAPI | REST API server |
| Web Frontend | Vanilla HTML/CSS/JS | Single-page application |
| Data Storage | JSON file | Persistent task storage |

### 2.2 File Structure

```
todo-app/
├── prompt.txt          # Original specification
├── todo.py            # CLI implementation
├── main.py            # Web server
├── static/
│   └── index.html     # Web UI
├── test_todo.py       # Unit tests
└── tasks.json         # Data storage (generated)
```

---

## 3. Data Models

### 3.1 Task Schema

```json
{
  "id": "integer",
  "title": "string",
  "completed": "boolean",
  "priority": "string",
  "due_date": "string|null",
  "tags": "string[]"
}
```

#### Field Specifications

| Field | Type | Required | Default | Validation |
|-------|------|----------|---------|------------|
| id | integer | Yes | auto-increment | unique |
| title | string | Yes | - | 1-200 chars |
| completed | boolean | No | false | - |
| priority | string | No | "medium" | high/medium/low |
| due_date | string\|null | No | null | YYYY-MM-DD |
| tags | string[] | No | [] | - |

### 3.2 Priority Values

- **high** - Urgent tasks
- **medium** - Normal tasks (default)
- **low** - Low priority tasks

---

## 4. CLI Specifications

### 4.1 Commands

| Command | Description |
|---------|-------------|
| `python todo.py` | Launch interactive CLI |

### 4.2 Menu Options

1. Add task
2. List tasks
3. List by tag
4. Search tasks
5. Complete task
6. Delete task
7. Edit task
8. Exit

### 4.3 Input Format

**Add Task:**
```
Task title: [user input]
Due date (YYYY-MM-DD, optional): [user input or empty]
Priority: 1=High, 2=Medium, 3=Low (default: 2): [1, 2, 3 or empty]
Tags (comma-separated, optional): [user input or empty]
```

---

## 5. Web API Specifications

### 5.1 Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/` | Web UI |
| GET | `/api/tasks` | Get all tasks |
| POST | `/api/tasks` | Create task |
| PUT | `/api/tasks/{id}` | Update task |
| DELETE | `/api/tasks/{id}` | Delete task |
| POST | `/api/tasks/{id}/toggle` | Toggle completion |
| POST | `/api/tasks/reorder` | Reorder tasks |
| GET | `/health` | Health check |

### 5.2 Request/Response Formats

#### Create Task (POST /api/tasks)

**Request Body:**
```json
{
  "title": "string",
  "completed": false,
  "priority": "medium",
  "due_date": "2025-01-15",
  "tags": ["work", "urgent"]
}
```

**Response (201):**
```json
{
  "title": "string",
  "completed": false,
  "priority": "medium",
  "due_date": "2025-01-15",
  "tags": ["work", "urgent"],
  "id": 1
}
```

#### Update Task (PUT /api/tasks/{id})

**Request Body:** (partial updates allowed)
```json
{
  "title": "updated title",
  "priority": "high"
}
```

---

## 6. Web UI Specifications

### 6.1 Features

| Feature | Description |
|---------|-------------|
| Add Task | Form with title, due date, priority, tags |
| Task List | Display all tasks with attributes |
| Toggle Complete | Click checkbox to mark complete |
| Delete Task | Delete button per task |
| Edit Task | Inline editing of title and metadata |
| Search | Filter tasks by title or tags |
| Filter | View All/Active/Completed |
| Dark Mode | Toggle between light/dark themes |
| Drag & Drop | Reorder tasks |

### 6.2 UI Layout

```
+------------------+
|       Header     |
|  Title  [Dark]   |
+------------------+
|    Add Task      |
| [Title__________]|
| [Due][Pri][Tags]|
| [Add Button]    |
+------------------+
|  Search | Filters|
+------------------+
|   Task List      |
| + Task 1 [tags]  |
| + Task 2 [tags]  |
| + Task 3 [tags]  |
+------------------+
|   Stats          |
| Total Active Done|
+------------------+
```

---

## 7. Unit Tests

### 7.1 Test Coverage Requirements

| Category | Coverage |
|----------|----------|
| Task CRUD | 100% |
| Data Persistence | 100% |
| Search Logic | 100% |
| Priority Sorting | 100% |
| Tag Filtering | 100% |

### 7.2 Test Files

- `test_todo.py` - All unit tests

### 7.3 Running Tests

```bash
python -m pytest test_todo.py -v
```

---

## 8. Constraints & Limitations

### 8.1 Phase I Constraints
- No deployment configurations
- No CI/CD pipelines
- No Docker containers
- No cloud services
- Local file-based storage only

### 8.2 Technical Constraints
- Python 3.11+
- No external database
- Single-user only
- Local storage file

---

## 9. Future Phases (Out of Scope)

- Phase III: User authentication
- Phase IV: Cloud sync
- Phase V: Mobile app

---

## 10. Deployment Specifications (Phase II)

### 10.1 Infrastructure

| Component | Technology | Purpose |
|-----------|------------|---------|
| Container | Docker | Application packaging |
| Platform | Railway | Cloud hosting |
| CI/CD | GitHub Actions | Automated deployment |
| Storage | Railway Volume | Persistent data |

### 10.2 Files

| File | Purpose |
|------|---------|
| `Dockerfile` | Docker image build configuration |
| `railway.json` | Railway deployment config |
| `.github/workflows/deploy.yml` | CI/CD pipeline |
| `requirements.txt` | Python dependencies |
| `.dockerignore` | Docker build exclusions |

### 10.3 Deployment Flow

```
GitHub Push
    ↓
GitHub Actions Triggered
    ↓
Build Docker Image
    ↓
Deploy to Railway
    ↓
App Live at railway.app URL
```

### 10.4 Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `PORT` | 8000 | HTTP port |
| `DATA_DIR` | /app/data | Data storage directory |
| `TASKS_FILE` | tasks.json | Tasks filename |

### 10.5 URLs

- **Repository:** https://github.com/shahjarar/todo-app
- **Production:** https://todo-app-production.up.railway.app

---

## 11. Acceptance Criteria

### 11.1 Functional
- [x] Tasks can be created with title
- [x] Tasks support due dates
- [x] Tasks support priorities (high/medium/low)
- [x] Tasks support tags
- [x] Tasks can be completed
- [x] Tasks can be deleted
- [x] Tasks can be edited
- [x] Tasks can be searched
- [x] Tasks can be filtered by tag
- [x] Web UI dark mode works

### 11.2 Non-Functional
- [x] 27 unit tests passing
- [x] Application runs locally without setup

### 11.3 Phase II Deployment
- [x] Dockerfile created
- [x] Railway deployment configured
- [x] CI/CD pipeline established
- [ ] Repository pushed to GitHub
- [ ] Application deployed to Railway
- [ ] Data persistence verified

---

## 12. Change Log

| Version | Date | Description |
|---------|------|-------------|
| 1.0.0 | 2025-12-30 | Initial Phase I spec |
| 1.1.0 | 2025-12-30 | Added Phase II deployment specs |
| 1.2.0 | 2025-12-30 | Phase II prep: Dockerfile, Railway config, CI/CD created (paused for spec review) |
| 1.3.0 | 2025-12-30 | Phase II in progress: Push to GitHub blocked - repo not created |

---

*Constitution Version: 1.3.0*
*Phase: II - Deployment Setup*
