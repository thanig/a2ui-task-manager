# Installation Guide for Task Manager A2UI Demo

## Quick Start (Simplified - No A2A Server)

The easiest way to see the A2UI messages is to run the test script:

```bash
cd task-manager-a2ui
python test_agent.py
```

This will show you all the A2UI JSONL messages the agent generates!

## Full Installation (With A2A Server)

To run the full server, you need to install the A2A SDK from the A2UI repository:

### Step 1: Install A2UI Python Extension

```bash
cd ../A2UI/a2a_agents/python/a2ui_extension
pip install -e .
```

### Step 2: Install Task Manager Dependencies

```bash
cd ../../../../task-manager-a2ui
pip install -r requirements.txt
```

### Step 3: Run the Server

```bash
cd agent
python server.py
```

## Alternative: Use the A2UI Samples

The A2UI repository has complete working samples with all dependencies already configured:

```bash
cd ../A2UI/samples/agent/adk/restaurant_finder
uv run .
```

Then in another terminal:
```bash
cd ../A2UI/samples/client/lit/shell
npm install
npm run dev
```

## What You've Learned

Even without running the full server, you've learned:
- ✅ How A2UI messages are structured (JSONL format)
- ✅ The three message types (beginRendering, surfaceUpdate, dataModelUpdate)
- ✅ How components reference each other by ID
- ✅ How data binding works with path notation
- ✅ How actions flow from UI back to agent

The `test_agent.py` script demonstrates all of this!
