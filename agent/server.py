"""
A2A Server for Task Manager Agent

This is the main entry point that starts the HTTP server.

Key Learning Points:
1. A2A protocol provides the transport layer for A2UI messages
2. The server exposes an agent card describing capabilities
3. A2UI extension is registered to enable UI generation
4. CORS is configured to allow browser clients to connect
"""

import logging
import os
from a2a.server.apps import A2AStarletteApplication
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import AgentCapabilities, AgentCard, AgentSkill
from a2ui.a2ui_extension import get_a2ui_agent_extension
from agent_executor import TaskManagerExecutor
from starlette.middleware.cors import CORSMiddleware
import uvicorn

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def main():
    """
    Starts the A2A server with A2UI support.
    
    Learning Point: The agent card describes what the agent can do.
    The A2UI extension tells clients this agent can generate UIs.
    """
    host = "localhost"
    port = 10003
    base_url = f"http://{host}:{port}"
    
    # Define agent capabilities
    # Learning Point: Extensions tell clients what protocols the agent supports
    capabilities = AgentCapabilities(
        streaming=True,
        extensions=[get_a2ui_agent_extension()]
    )
    
    # Define what this agent can do
    skill = AgentSkill(
        id="manage_tasks",
        name="Task Management",
        description="Helps you manage your tasks with an interactive UI",
        tags=["tasks", "productivity", "todo"],
        examples=["Show my tasks", "Add a new task"]
    )
    
    # Create the agent card (like a business card for the agent)
    agent_card = AgentCard(
        name="Task Manager Agent",
        description="A simple task manager demonstrating A2UI framework",
        url=base_url,
        version="1.0.0",
        default_input_modes=["text/plain"],
        default_output_modes=["text/plain", "application/a2ui+jsonl"],
        capabilities=capabilities,
        skills=[skill]
    )
    
    # Create the executor that runs our agent
    agent_executor = TaskManagerExecutor()
    
    # Set up request handler with in-memory task storage
    request_handler = DefaultRequestHandler(
        agent_executor=agent_executor,
        task_store=InMemoryTaskStore()
    )
    
    # Build the A2A server application
    server = A2AStarletteApplication(
        agent_card=agent_card,
        http_handler=request_handler
    )
    
    app = server.build()
    
    # Add CORS middleware to allow browser clients
    # Learning Point: Browsers need CORS headers to connect to the agent
    app.add_middleware(
        CORSMiddleware,
        allow_origin_regex=r"http://localhost:\d+",
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"]
    )
    
    logger.info(f"🚀 Task Manager Agent starting on {base_url}")
    logger.info("📋 Agent supports A2UI for rich interactive UIs")
    logger.info("💡 Connect a client to start managing tasks!")
    
    # Start the server
    uvicorn.run(app, host=host, port=port)


if __name__ == "__main__":
    main()
