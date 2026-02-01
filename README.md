# 📋 Task Manager - A2UI Framework Demo

A simple task management application built to demonstrate the **A2UI (Agent-to-User Interface)** framework. This project shows how AI agents can generate rich, interactive UIs using declarative JSON messages.

## 🎯 Learning Objectives

This application teaches you:

1. **A2UI Message Structure** - How to construct declarative UI messages
2. **Component Composition** - Building UIs from basic components
3. **Data Binding** - Connecting UI to data using path references
4. **Agent-to-Client Communication** - Using A2A protocol for transport
5. **Progressive Rendering** - Streaming UI updates incrementally

## 🏗️ Architecture

```
┌─────────────────┐         A2A Protocol        ┌──────────────────┐
│                 │  ◄──────────────────────►   │                  │
│  Python Agent   │    (A2UI JSON Messages)     │   HTML Client    │
│  (Port 10003)   │                             │  (Browser)       │
│                 │                             │                  │
└─────────────────┘                             └──────────────────┘
```

## 📦 What's Inside

### Agent (`/agent`)

- **`a2ui_templates.py`** - A2UI message templates (JSONL format)
- **`task_manager_agent.py`** - Core agent logic and state management
- **`agent_executor.py`** - Bridges A2A protocol with agent
- **`server.py`** - A2A HTTP server entry point

### Client (`/client`)

- **`index.html`** - Simple web client that connects to the agent

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or later
- Node.js 18+ (optional, for full A2UI renderer)

### Step 1: Install Dependencies

```bash
cd task-manager-a2ui
pip install -e .
```

Or using uv (recommended):

```bash
cd task-manager-a2ui
uv pip install -e .
```

### Step 2: Start the Agent Server

```bash
cd agent
python server.py
```

You should see:
```
🚀 Task Manager Agent starting on http://localhost:10003
📋 Agent supports A2UI for rich interactive UIs
💡 Connect a client to start managing tasks!
```

### Step 3: Open the Client

Open `client/index.html` in your browser, or use a simple HTTP server:

```bash
cd client
python -m http.server 8000
```

Then visit: http://localhost:8000

## 📚 Understanding the Code

### 1. A2UI Message Types

The agent generates three types of messages:

#### **beginRendering** - Initialize a surface
```json
{"beginRendering": {"surfaceId": "default", "root": "root-column", "styles": {...}}}
```

#### **surfaceUpdate** - Define component structure
```json
{"surfaceUpdate": {"surfaceId": "default", "components": [
  {"id": "root-column", "component": {"Column": {"children": {...}}}}
]}}
```

#### **dataModelUpdate** - Populate data
```json
{"dataModelUpdate": {"surfaceId": "default", "path": "/", "contents": [...]}}
```

### 2. Component Hierarchy

Components reference each other by ID:

```
Column (root-column)
├── Text (title-heading)
├── Button (add-button)
│   └── Text (add-button-text)
└── List (task-list)
    └── Card (task-card-template) [repeated for each task]
        └── Column (task-card-content)
            ├── Row (task-header-row)
            │   ├── CheckBox (task-status-checkbox)
            │   └── Text (task-title)
            ├── Text (task-description)
            └── Row (task-actions-row)
                └── Button (delete-button)
```

### 3. Data Binding

Components bind to data using path notation:

```json
{"component": {"Text": {"text": {"path": "/tasks/0/title"}}}}
```

This references: `dataModel.tasks[0].title`

### 4. Actions

Buttons trigger actions that are sent back to the agent:

```json
{"action": {"name": "delete_task", "context": [
  {"key": "taskId", "value": {"path": "id"}}
]}}
```

## 🔍 Code Walkthrough

### How the Agent Generates UI

1. **User connects** → Agent sends initial task list UI
2. **User clicks "Add Task"** → Agent sends form UI on new surface
3. **User submits form** → Agent receives action, updates state, regenerates UI
4. **User toggles checkbox** → Agent updates task status, sends new data

### Message Flow Example

```python
# In task_manager_agent.py
def _show_task_list(self):
    messages = []
    # 1. Structure
    messages.append(TASK_LIST_TEMPLATE)
    messages.append(TASK_CARD_TEMPLATE)
    # 2. Data
    messages.append(create_task_list_data(self.tasks))
    return "\n".join(messages)  # JSONL format
```

## 🎓 Key Concepts Explained

### Why JSONL (JSON Lines)?

Each line is a separate JSON object. This allows:
- **Progressive rendering** - Send messages as they're generated
- **Easy parsing** - Process one message at a time
- **Streaming** - No need to wait for complete response

### Why Separate Structure and Data?

- **Structure** (components) changes rarely
- **Data** (values) changes frequently
- Updating just data is more efficient than regenerating everything

### Why Use IDs Instead of Nesting?

```json
// ❌ Nested (hard for LLMs to generate)
{"Column": {"children": [
  {"Card": {"child": {"Text": {...}}}}
]}}

// ✅ Flat with IDs (LLM-friendly)
{"id": "col1", "component": {"Column": {"children": ["card1"]}}}
{"id": "card1", "component": {"Card": {"child": "text1"}}}
{"id": "text1", "component": {"Text": {...}}}
```

Flat structure is easier for LLMs to generate incrementally!

## 🧪 Testing the Agent

Test the agent directly:

```bash
cd agent
python -c "
from task_manager_agent import TaskManagerAgent
agent = TaskManagerAgent()
print(agent.handle_message('show tasks'))
"
```

You'll see JSONL output with A2UI messages!

## 🔗 Next Steps

### To See Full Rendering

1. Clone the A2UI repository (already done in parent directory)
2. Use the Lit renderer from `A2UI/renderers/lit`
3. Connect it to this agent

### To Extend This Demo

- Add task priorities or due dates
- Implement task filtering
- Add task categories
- Persist tasks to a database

## 📖 Resources

- [A2UI Documentation](https://a2ui.org)
- [A2UI GitHub](https://github.com/google/A2UI)
- [A2A Protocol](https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/)

## 💡 Tips for Learning

1. **Start with templates** - Look at `a2ui_templates.py` to understand message structure
2. **Trace the flow** - Follow a button click from UI → action → agent → new UI
3. **Experiment** - Modify templates and see how the output changes
4. **Read comments** - Every file has detailed explanations

## 🤝 Contributing

This is a learning demo! Feel free to:
- Add more features
- Improve the UI templates
- Add better error handling
- Create additional examples

---

**Built with ❤️ to demonstrate A2UI framework concepts**
