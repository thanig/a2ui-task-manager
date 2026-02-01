"""
Task Manager Agent

This agent manages a simple in-memory task list and generates A2UI messages
to display the UI and handle user interactions.

Key Learning Points:
1. The agent maintains state (task list)
2. It responds to user messages and actions
3. It generates A2UI JSONL messages to update the UI
4. Actions from the UI (button clicks) come back as context
"""

import json
import uuid
from typing import List, Dict, Any
from a2ui_templates import (
    TASK_LIST_TEMPLATE,
    TASK_CARD_TEMPLATE,
    ADD_TASK_FORM_TEMPLATE,
    create_task_list_data
)


class TaskManagerAgent:
    """
    Simple task manager that demonstrates A2UI concepts.
    
    The agent maintains a list of tasks and generates A2UI messages
    to render the UI based on the current state.
    """
    
    def __init__(self):
        # In-memory task storage
        self.tasks: List[Dict[str, Any]] = [
            {
                "id": str(uuid.uuid4()),
                "title": "Learn A2UI Framework",
                "description": "Understand how agents generate declarative UIs",
                "completed": False
            },
            {
                "id": str(uuid.uuid4()),
                "title": "Build Sample Application",
                "description": "Create a task manager to practice A2UI concepts",
                "completed": False
            }
        ]
    
    def handle_message(self, user_message: str, action_context: Dict[str, Any] = None) -> str:
        """
        Main entry point for handling user messages and actions.
        """
        # Handle actions from the UI
        if action_context:
            action_name = action_context.get("name")
            
            if action_name == "chat":
                # Handle natural language chat
                user_text = action_context.get("message", "")
                return self._process_natural_language(user_text)
            
            elif action_name == "show_add_form":
                return self._show_add_form()
            elif action_name == "add_task":
                return self._add_task(action_context)
            elif action_name == "toggle_task":
                return self._toggle_task(action_context)
            elif action_name == "delete_task":
                return self._delete_task(action_context)
            elif action_name == "cancel_add":
                return self._show_task_list()
        
        # Default: show the task list
        return self._show_task_list()

    def _process_natural_language(self, text: str) -> str:
        """
        Process natural language commands (Simple Rule-Based Implementation).
        
        In a real AG UI scenario, this would use an LLM (like Gemini).
        Here we use simple keyword matching for demonstration.
        """
        text = text.lower().strip()
        response_text = "I didn't understand that command."
        
        # 1. Add Task
        if text.startswith("add task") or text.startswith("add"):
            # Extract title
            title = text.replace("add task", "").replace("add", "").strip()
            if title:
                new_task = {
                    "id": str(uuid.uuid4()),
                    "title": title,
                    "description": "Added via Chat Copilot",
                    "completed": False
                }
                self.tasks.append(new_task)
                response_text = f"I've added '{title}' to your list."
            else:
                response_text = "What task would you like me to add?"

        # 2. Delete Task
        elif "delete" in text or "remove" in text:
            # Try to find "first", "last", or "complete"
            if "completed" in text or "done" in text:
                initial_count = len(self.tasks)
                self.tasks = [t for t in self.tasks if not t["completed"]]
                removed = initial_count - len(self.tasks)
                response_text = f"Removed {removed} completed tasks."
            elif "all" in text:
                self.tasks = []
                response_text = "Cleared all tasks."
            else:
                # Default to deleting the last one for demo
                if self.tasks:
                    removed = self.tasks.pop()
                    response_text = f"Deleted '{removed['title']}'."
                else:
                    response_text = "No tasks to delete."

        # 3. Toggle/Complete
        elif "mark" in text or "complete" in text or "finish" in text:
            if "all" in text:
                for t in self.tasks:
                    t["completed"] = True
                response_text = "Marked all tasks as completed."
            elif self.tasks:
                # Mark the last added task
                self.tasks[-1]["completed"] = True
                response_text = f"Marked '{self.tasks[-1]['title']}' as completed."
            else:
                response_text = "No tasks to complete."
                
        # 4. Help / Greetings
        elif "help" in text or "hello" in text or "hi" in text:
            response_text = "I can help you manage tasks! Try saying:\n- 'Add task Buy Milk'\n- 'Mark all as done'\n- 'Delete completed tasks'"

        # Generate the Chat Response + UI Updates
        # We append a special "chatResponse" message to the stream
        
        ui_updates = create_task_list_data(self.tasks)
        chat_message = json.dumps({
            "chatResponse": {
                "text": response_text,
                "role": "agent"
            }
        })
        
        return f"{ui_updates}\n{chat_message}"

    
    def _show_task_list(self) -> str:
        """
        Generates A2UI messages to display the task list.
        
        Returns:
            JSONL with beginRendering, surfaceUpdate (structure), 
            surfaceUpdate (card template), and dataModelUpdate (data)
            
        Learning Point: Multiple messages are sent as separate lines.
        The order matters: structure first, then data.
        """
        messages = []
        
        # 1. Begin rendering and define main structure
        messages.append(TASK_LIST_TEMPLATE.strip())
        
        # 2. Define the task card template
        messages.append(TASK_CARD_TEMPLATE.strip())
        
        # 3. Populate with actual task data
        messages.append(create_task_list_data(self.tasks))
        
        return "\n".join(messages)
    
    def _show_add_form(self) -> str:
        """
        Shows the "Add Task" form on a new surface.
        
        Learning Point: We use a different surfaceId ("add-form") to show
        a separate UI. This could be rendered as a modal or new screen.
        """
        return ADD_TASK_FORM_TEMPLATE.strip()
    
    def _add_task(self, context: Dict[str, Any]) -> str:
        """
        Adds a new task and returns to the task list.
        
        Learning Point: Actions include context with the form data.
        We extract it, update our state, and regenerate the UI.
        """
        title = context.get("title", "Untitled Task")
        description = context.get("description", "")
        
        new_task = {
            "id": str(uuid.uuid4()),
            "title": title,
            "description": description,
            "completed": False
        }
        
        self.tasks.append(new_task)
        
        # Delete the form surface and show updated task list
        messages = [
            '{"deleteSurface": {"surfaceId": "add-form", "delete": true}}',
            self._show_task_list()
        ]
        
        return "\n".join(messages)
    
    def _toggle_task(self, context: Dict[str, Any]) -> str:
        """
        Toggles a task's completion status.
        
        Learning Point: We can send incremental updates instead of
        regenerating the entire UI. Here we regenerate for simplicity.
        """
        task_id = context.get("taskId")
        
        for task in self.tasks:
            if task["id"] == task_id:
                task["completed"] = not task["completed"]
                break
        
        # Send updated data
        return create_task_list_data(self.tasks)
    
    def _delete_task(self, context: Dict[str, Any]) -> str:
        """
        Deletes a task from the list.
        """
        task_id = context.get("taskId")
        
        self.tasks = [t for t in self.tasks if t["id"] != task_id]
        
        # Regenerate the task list
        return create_task_list_data(self.tasks)
