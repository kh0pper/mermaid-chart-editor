# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Overview

A browser-based Mermaid diagram editor application that provides real-time rendering of Mermaid.js diagrams with export capabilities. The application consists of a simple Python HTTP server and standalone HTML/JavaScript interfaces.

## Key Commands

### Running the Application

```bash
# Primary method - Python server with auto-port detection and browser launch
python3 server.py

# Alternative - Direct browser access (no server needed)
open index.html         # macOS
xdg-open index.html    # Linux

# Alternative - Manual HTTP server
python3 -m http.server 8080
```

### Testing and Debugging

```bash
# Open test page for Mermaid functionality verification
# Navigate to: http://localhost:[PORT]/test.html

# Check server output for port conflicts
# Server automatically finds available port starting from 8080
```

## Architecture and File Structure

### Core Files

- **index.html**: Original Mermaid editor with split-pane interface, uses window.load event for initialization
- **index-v2.html**: Alternative implementation using mermaid.run() API for more reliable rendering
- **server.py**: Python HTTP server with automatic port detection (8080-8089), CORS headers, and auto-browser launch
- **test.html**: Diagnostic page for testing Mermaid library functionality
- **mermaid.min.js**: Mermaid v11.4.0 library (upgraded from v10.6.1 for better ER diagram support)

### Technical Implementation Details

**Rendering Approach (index.html)**:
- Uses `mermaid.render()` API with unique container IDs
- Implements SVG dimension fixing for visibility issues (null height bug)
- Debounced input handling (300ms delay) for performance
- Security level set to 'loose' for broader diagram support

**Rendering Approach (index-v2.html)**:
- Uses `mermaid.run()` API with class-based selection
- Direct DOM manipulation approach (simpler, more reliable)
- Includes debug logging for troubleshooting

**Common Issues and Solutions**:
- SVG elements rendering with null height: Fixed by forcing minimum height and viewBox attributes
- Port conflicts: Server automatically finds next available port
- Mermaid initialization timing: Wrapped in window.load event listener
- ER diagram syntax compatibility: Upgraded to Mermaid v11.4.0

### Supported Diagram Types

The editor includes pre-configured examples for:
- Flowcharts (`graph TD`)
- Sequence diagrams (`sequenceDiagram`)
- ER diagrams (`erDiagram`)
- Class diagrams (`classDiagram`)
- State diagrams (`stateDiagram-v2`)
- Gantt charts (`gantt`)
- Pie charts (`pie`)
- User journey maps (`journey`)
- Git graphs (`gitGraph`)

### Export Functionality

Both versions support:
- SVG export via XMLSerializer
- PNG export via Canvas API conversion
- Copy to clipboard functionality (v2 only)

## Important Notes

- The application requires no build process or dependencies beyond Python 3
- CORS headers are enabled for local development
- Browser auto-opens 1 second after server start
- Mermaid theme options: default, dark, forest, neutral
- Error messages display in preview panel with red background
- Console logging enabled for debugging rendering issues