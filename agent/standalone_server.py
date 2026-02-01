"""
Simplified Standalone Server (No A2A SDK Required)

This is a minimal HTTP server that demonstrates A2UI message generation
without requiring the full A2A SDK installation.

Run this to see the agent in action!
"""

from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import sys
import os

# Add agent directory to path
sys.path.insert(0, os.path.dirname(__file__))

from task_manager_agent import TaskManagerAgent


class A2UIHandler(BaseHTTPRequestHandler):
    """Simple HTTP handler that serves A2UI messages."""
    
    # Shared agent instance
    agent = TaskManagerAgent()
    
    def do_GET(self):
        """Handle GET requests."""
        if self.path == '/':
            # Serve a simple info page
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            html = """
            <!DOCTYPE html>
            <html>
            <head>
                <title>A2UI Task Manager - Standalone Demo</title>
                <style>
                    body {
                        font-family: 'Inter', sans-serif;
                        max-width: 800px;
                        margin: 50px auto;
                        padding: 20px;
                        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                        color: white;
                    }
                    .container {
                        background: white;
                        color: #333;
                        padding: 30px;
                        border-radius: 10px;
                        box-shadow: 0 10px 40px rgba(0,0,0,0.3);
                    }
                    h1 { color: #6366f1; }
                    pre {
                        background: #f5f5f5;
                        padding: 15px;
                        border-radius: 5px;
                        overflow-x: auto;
                        font-size: 12px;
                    }
                    .endpoint {
                        background: #eff6ff;
                        padding: 10px;
                        margin: 10px 0;
                        border-left: 4px solid #3b82f6;
                    }
                    code {
                        background: #f0f0f0;
                        padding: 2px 6px;
                        border-radius: 3px;
                    }
                </style>
            </head>
            <body>
                <div class="container">
                    <h1>📋 A2UI Task Manager - Standalone Demo</h1>
                    <p>This is a simplified server demonstrating A2UI message generation.</p>
                    
                    <h2>Available Endpoints:</h2>
                    
                    <div class="endpoint">
                        <strong>GET /tasks</strong><br>
                        Returns A2UI JSONL messages for the task list view
                    </div>
                    
                    <div class="endpoint">
                        <strong>GET /add-form</strong><br>
                        Returns A2UI JSONL messages for the add task form
                    </div>
                    
                    <div class="endpoint">
                        <strong>POST /action</strong><br>
                        Send actions like: <code>{"name": "add_task", "title": "...", "description": "..."}</code>
                    </div>
                    
                    <h2>Try It:</h2>
                    <pre>curl http://localhost:8080/tasks</pre>
                    <pre>curl http://localhost:8080/add-form</pre>
                    <pre>curl -X POST http://localhost:8080/action -H "Content-Type: application/json" -d '{"name":"add_task","title":"New Task","description":"Test"}'</pre>
                    
                    <h2>What You're Seeing:</h2>
                    <p>Each endpoint returns valid A2UI JSONL messages that describe the UI structure and data.
                    These messages can be rendered by any A2UI-compatible client!</p>
                </div>
            </body>
            </html>
            """
            self.wfile.write(html.encode())
            
        elif self.path == '/tasks':
            # Return task list A2UI messages
            self.send_response(200)
            self.send_header('Content-type', 'application/a2ui+jsonl')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            response = self.agent._show_task_list()
            self.wfile.write(response.encode())
            
        elif self.path == '/add-form':
            # Return add form A2UI messages
            self.send_response(200)
            self.send_header('Content-type', 'application/a2ui+jsonl')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            response = self.agent._show_add_form()
            self.wfile.write(response.encode())
            
        else:
            self.send_error(404, 'Not Found')
    
    def do_POST(self):
        """Handle POST requests for actions."""
        if self.path == '/action':
            # Read the request body
            content_length = int(self.headers['Content-Length'])
            body = self.rfile.read(content_length)
            action_context = json.loads(body.decode())
            
            # Process the action
            response = self.agent.handle_message("", action_context)
            
            self.send_response(200)
            self.send_header('Content-type', 'application/a2ui+jsonl')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(response.encode())
        else:
            self.send_error(404, 'Not Found')
    
    def do_OPTIONS(self):
        """Handle CORS preflight requests."""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
    
    def log_message(self, format, *args):
        """Custom logging."""
        print(f"[{self.log_date_time_string()}] {format % args}")


def main():
    """Start the standalone server."""
    host = 'localhost'
    port = 8080
    
    server = HTTPServer((host, port), A2UIHandler)
    
    print("=" * 70)
    print("  🚀 A2UI Task Manager - Standalone Server")
    print("=" * 70)
    print(f"\n  Server running at: http://{host}:{port}")
    print(f"\n  📋 Try these endpoints:")
    print(f"     • http://{host}:{port}/tasks")
    print(f"     • http://{host}:{port}/add-form")
    print(f"\n  💡 This server demonstrates A2UI message generation")
    print(f"     without requiring the full A2A SDK!")
    print(f"\n  Press Ctrl+C to stop\n")
    print("=" * 70)
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n\n✅ Server stopped")
        server.shutdown()


if __name__ == "__main__":
    main()
