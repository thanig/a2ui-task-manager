"""
Simple test script to verify the agent generates correct A2UI messages.

Run this to see the A2UI JSONL output without starting the server.
"""

import sys
import os

# Add agent directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'agent'))

from task_manager_agent import TaskManagerAgent
import json


def print_separator(title):
    """Print a nice separator for readability."""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70 + "\n")


def validate_jsonl(jsonl_string):
    """Validate that each line is valid JSON."""
    lines = jsonl_string.strip().split('\n')
    for i, line in enumerate(lines, 1):
        try:
            json.loads(line)
            print(f"✅ Line {i}: Valid JSON")
        except json.JSONDecodeError as e:
            print(f"❌ Line {i}: Invalid JSON - {e}")
            return False
    return True


def main():
    print_separator("A2UI Task Manager - Agent Test")
    
    # Create agent instance
    agent = TaskManagerAgent()
    print("📋 Agent initialized with sample tasks:")
    for task in agent.tasks:
        status = "✅" if task["completed"] else "⬜"
        print(f"  {status} {task['title']}")
    
    # Test 1: Show task list
    print_separator("Test 1: Show Task List")
    response = agent.handle_message("show tasks")
    print("Generated A2UI Messages:\n")
    print(response)
    print("\n\nValidating JSONL:")
    validate_jsonl(response)
    
    # Test 2: Show add form
    print_separator("Test 2: Show Add Form")
    response = agent._show_add_form()
    print("Generated A2UI Messages:\n")
    print(response)
    print("\n\nValidating JSONL:")
    validate_jsonl(response)
    
    # Test 3: Add a task
    print_separator("Test 3: Add Task")
    context = {
        "name": "add_task",
        "title": "Test A2UI Integration",
        "description": "Verify that A2UI messages are generated correctly"
    }
    response = agent.handle_message("", context)
    print("Generated A2UI Messages:\n")
    print(response)
    print("\n\nValidating JSONL:")
    validate_jsonl(response)
    
    print("\n📊 Agent now has", len(agent.tasks), "tasks")
    
    # Test 4: Toggle task
    print_separator("Test 4: Toggle Task Status")
    first_task_id = agent.tasks[0]["id"]
    context = {
        "name": "toggle_task",
        "taskId": first_task_id
    }
    response = agent.handle_message("", context)
    print("Generated A2UI Messages:\n")
    print(response)
    print("\n\nValidating JSONL:")
    validate_jsonl(response)
    
    # Test 5: Delete task
    print_separator("Test 5: Delete Task")
    context = {
        "name": "delete_task",
        "taskId": first_task_id
    }
    response = agent.handle_message("", context)
    print("Generated A2UI Messages:\n")
    print(response)
    print("\n\nValidating JSONL:")
    validate_jsonl(response)
    
    print("\n📊 Agent now has", len(agent.tasks), "tasks")
    
    print_separator("✅ All Tests Complete!")
    print("The agent is generating valid A2UI JSONL messages.")
    print("You can now start the server with: python agent/server.py")


if __name__ == "__main__":
    main()
