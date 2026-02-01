# AG UI Integration Plan (Chat + Agentic Control)

## Goal
Integrate **AG UI** (Agentic UI) concepts into the existing Task Manager application. This involves adding a conversational interface ("Copilot") that allows users to control the application using natural language, similar to how frameworks like CopilotKit operate.

## Why AG UI?
AG UI allows users to interact with applications through conversation, not just buttons. It syncs the chat context with the application state, enabling "Agentic" workflows where the AI can take actions on behalf of the user.

## Proposed Changes

### 1. Agent Logic (`agent/task_manager_agent.py`)
Enhance the agent to understand natural language commands.

#### [MODIFY] [task_manager_agent.py](file:///Users/thani/.gemini/antigravity/playground/celestial-feynman/task-manager-a2ui/agent/task_manager_agent.py)
- **New Method**: `_process_natural_language(user_message)`
- **Logic**:
    - Parse simple commands like "add task [title]", "delete task [index]", "mark [index] as done".
    - Determine the appropriate action.
    - Generate A2UI messages to update the UI *and* return a chat response.
- **Update**: `handle_message` to route string messages to the NL processor.

### 2. Client UI (`client/index.html`)
Add a modern Chat Sidebar to visualize the conversation.

#### [MODIFY] [index.html](file:///Users/thani/.gemini/antigravity/playground/celestial-feynman/task-manager-a2ui/client/index.html)
- **Layout**: Resize main grid to accommodate a right-side chat panel.
- **Components**:
    - Chat History (User vs Agent messages).
    - Input Field (Text + Send button).
- **Logic**:
    - Send text input to `POST /action` (using a special action type `chat`).
    - Display agent text responses in the chat.
    - Update the main UI based on accompanying A2UI updates.

### 3. Server (`agent/standalone_server.py`)
Ensure the server handles the chat action correctly.

#### [MODIFY] [standalone_server.py](file:///Users/thani/.gemini/antigravity/playground/celestial-feynman/task-manager-a2ui/agent/standalone_server.py)
- No major changes needed if we piggyback on `POST /action`, but we'll verify it passes the full message context.

## User Experience Flow
1. User types "Add a task to buy milk" in the chat.
2. Client sends `{"name": "chat", "message": "Add a task to buy milk"}` to server.
3. Agent analyzes text -> identifies `add_task` intent -> extracts title "buy milk".
4. Agent adds task to state.
5. Agent returns:
    - **A2UI**: Updated task list data.
    - **Chat Response**: "I've added 'buy milk' to your list."
6. Client renders new list and shows agent message.

## Verification Plan
1. **Manual Test**:
    - Type "add task testing chat" -> Verify task appears in list.
    - Type "delete first task" -> Verify removal.
    - Type "help" -> Verify agent explanation.
