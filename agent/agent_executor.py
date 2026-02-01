"""
Agent Executor for A2A Protocol

This module handles the execution of agent tasks and streaming of A2UI responses.

Key Learning Points:
1. The executor bridges between A2A protocol and our agent
2. It handles streaming responses (sending UI updates progressively)
3. It processes actions from the UI and routes them to the agent
"""

import asyncio
from typing import AsyncIterator
from a2a.server.agent_executor import AgentExecutor
from a2a.types import (
    AgentTask,
    AgentTaskStatus,
    ContentPart,
    TextContentPart,
    A2UIContentPart
)
from task_manager_agent import TaskManagerAgent


class TaskManagerExecutor(AgentExecutor):
    """
    Executor that runs the task manager agent and streams A2UI responses.
    
    This is the glue between the A2A protocol server and our agent logic.
    """
    
    def __init__(self):
        self.agent = TaskManagerAgent()
    
    async def execute_task(
        self,
        task: AgentTask,
        status_callback=None
    ) -> AsyncIterator[ContentPart]:
        """
        Executes a task and yields content parts (A2UI messages).
        
        Args:
            task: The agent task containing user message and context
            status_callback: Optional callback for status updates
            
        Yields:
            ContentPart objects containing A2UI JSONL
            
        Learning Point: A2UI messages are sent as A2UIContentPart objects.
        Each line of JSONL becomes a separate message.
        """
        # Update status to running
        if status_callback:
            await status_callback(AgentTaskStatus.RUNNING)
        
        # Extract user message
        user_message = ""
        action_context = None
        
        if task.input and task.input.parts:
            for part in task.input.parts:
                if isinstance(part, TextContentPart):
                    user_message = part.text
                # Check for action context from UI interactions
                if hasattr(part, 'action'):
                    action_context = part.action
        
        # Get A2UI response from agent
        a2ui_response = self.agent.handle_message(user_message, action_context)
        
        # Split JSONL into individual messages and stream them
        # Learning Point: Progressive rendering - send each message separately
        for line in a2ui_response.split('\n'):
            if line.strip():
                # Yield each A2UI message as a separate content part
                yield A2UIContentPart(jsonl=line.strip())
                # Small delay to simulate progressive rendering
                await asyncio.sleep(0.05)
        
        # Update status to completed
        if status_callback:
            await status_callback(AgentTaskStatus.COMPLETED)
