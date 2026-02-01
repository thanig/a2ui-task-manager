"""
A2UI Message Templates for Task Manager

This file contains the A2UI JSON message templates that define the UI structure.
Each template is a string that will be populated with actual data by the agent.

Key Learning Points:
1. A2UI messages are JSONL (JSON Lines) - one JSON object per line
2. Three message types: beginRendering, surfaceUpdate, dataModelUpdate
3. Components reference each other by ID
4. Data binding uses path notation (e.g., "/tasks/0/title")
"""

# Template for the main task list view
# This shows a column layout with a heading, add button, and a list of tasks
TASK_LIST_TEMPLATE = """{"beginRendering": {"surfaceId": "default", "root": "root-column", "styles": {"primaryColor": "#6366f1", "font": "Inter"}}}
{"surfaceUpdate": {"surfaceId": "default", "components": [{"id": "root-column", "component": {"Column": {"children": {"explicitList": ["title-heading", "add-button", "task-list"]}}}}, {"id": "title-heading", "component": {"Text": {"usageHint": "h1", "text": {"literalString": "📋 My Tasks"}}}}, {"id": "add-button", "component": {"Button": {"child": "add-button-text", "primary": true, "action": {"name": "show_add_form"}}}}, {"id": "add-button-text", "component": {"Text": {"text": {"literalString": "➕ Add New Task"}}}}, {"id": "task-list", "component": {"List": {"direction": "vertical", "children": {"template": {"componentId": "task-card-template", "dataBinding": "/tasks"}}}}}]}}"""

# Template for individual task cards
# This defines how each task appears in the list
TASK_CARD_TEMPLATE = """{"surfaceUpdate": {"surfaceId": "default", "components": [{"id": "task-card-template", "component": {"Card": {"child": "task-card-content"}}}, {"id": "task-card-content", "component": {"Column": {"children": {"explicitList": ["task-header-row", "task-description", "task-actions-row"]}}}}, {"id": "task-header-row", "component": {"Row": {"children": {"explicitList": ["task-status-checkbox", "task-title"]}}}}, {"id": "task-status-checkbox", "component": {"CheckBox": {"label": {"literalString": ""}, "value": {"path": "completed"}, "action": {"name": "toggle_task", "context": [{"key": "taskId", "value": {"path": "id"}}]}}}}, {"id": "task-title", "component": {"Text": {"usageHint": "h3", "text": {"path": "title"}}}}, {"id": "task-description", "component": {"Text": {"text": {"path": "description"}}}}, {"id": "task-actions-row", "component": {"Row": {"children": {"explicitList": ["delete-button"]}}}}, {"id": "delete-button", "component": {"Button": {"child": "delete-button-text", "action": {"name": "delete_task", "context": [{"key": "taskId", "value": {"path": "id"}}]}}}}, {"id": "delete-button-text", "component": {"Text": {"text": {"literalString": "🗑️ Delete"}}}}]}}"""

# Template for the "Add Task" form
# This shows a form with input fields and a submit button
ADD_TASK_FORM_TEMPLATE = """{"beginRendering": {"surfaceId": "add-form", "root": "form-column", "styles": {"primaryColor": "#6366f1", "font": "Inter"}}}
{"surfaceUpdate": {"surfaceId": "add-form", "components": [{"id": "form-column", "component": {"Column": {"children": {"explicitList": ["form-title", "title-field", "description-field", "form-buttons"]}}}}, {"id": "form-title", "component": {"Text": {"usageHint": "h2", "text": {"literalString": "Add New Task"}}}}, {"id": "title-field", "component": {"TextField": {"label": {"literalString": "Task Title"}, "text": {"path": "newTask/title"}}}}, {"id": "description-field", "component": {"TextField": {"label": {"literalString": "Description"}, "text": {"path": "newTask/description"}}}}, {"id": "form-buttons", "component": {"Row": {"children": {"explicitList": ["submit-button", "cancel-button"]}}}}, {"id": "submit-button", "component": {"Button": {"child": "submit-text", "primary": true, "action": {"name": "add_task", "context": [{"key": "title", "value": {"path": "newTask/title"}}, {"key": "description", "value": {"path": "newTask/description"}}]}}}}, {"id": "submit-text", "component": {"Text": {"text": {"literalString": "✅ Add Task"}}}}, {"id": "cancel-button", "component": {"Button": {"child": "cancel-text", "action": {"name": "cancel_add"}}}}, {"id": "cancel-text", "component": {"Text": {"text": {"literalString": "❌ Cancel"}}}}]}}
{"dataModelUpdate": {"surfaceId": "add-form", "path": "/", "contents": [{"key": "newTask", "valueMap": [{"key": "title", "valueString": ""}, {"key": "description", "valueString": ""}]}]}}"""


def create_task_list_data(tasks):
    """
    Creates a dataModelUpdate message with the actual task data.
    
    Args:
        tasks: List of task dictionaries with id, title, description, completed
        
    Returns:
        JSONL string with dataModelUpdate message
        
    Learning Point: This shows how to populate the data model that components bind to.
    The path "/tasks" corresponds to the dataBinding in the List component.
    """
    import json
    
    task_items = []
    for i, task in enumerate(tasks):
        task_items.append({
            "key": str(i),
            "valueMap": [
                {"key": "id", "valueString": task["id"]},
                {"key": "title", "valueString": task["title"]},
                {"key": "description", "valueString": task["description"]},
                {"key": "completed", "valueBoolean": task["completed"]}
            ]
        })
    
    data_update = {
        "dataModelUpdate": {
            "surfaceId": "default",
            "path": "/",
            "contents": [
                {"key": "tasks", "valueList": task_items}
            ]
        }
    }
    
    return json.dumps(data_update)

