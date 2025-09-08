# Mermaid Chart Runtime

A browser-based Mermaid diagram editor with live preview and export capabilities.

## Features

- **Live Preview**: See your diagrams render in real-time as you type
- **Multiple Diagram Types**: Flowcharts, sequence diagrams, Gantt charts, class diagrams, state diagrams, ER diagrams, user journeys, git graphs, and pie charts
- **Theme Support**: Switch between different themes (Default, Dark, Forest, Neutral)
- **Export Options**: Download diagrams as SVG or PNG
- **Example Templates**: Quick-start with pre-built diagram examples

## Quick Start

### Option 1: Python Server (Recommended)
```bash
python3 server.py
```
The browser will open automatically at http://localhost:8080

### Option 2: Direct File Access
Simply open `index.html` in your browser:
```bash
open index.html  # macOS
xdg-open index.html  # Linux
start index.html  # Windows
```

### Option 3: Using any HTTP server
```bash
# Using Python's built-in server
python3 -m http.server 8080

# Using Node.js http-server
npx http-server -p 8080

# Using PHP
php -S localhost:8080
```

## Mermaid Syntax Examples

### Flowchart
```mermaid
graph TD
    A[Start] --> B{Decision}
    B -->|Yes| C[Do this]
    B -->|No| D[Do that]
```

### Sequence Diagram
```mermaid
sequenceDiagram
    Alice->>Bob: Hello Bob!
    Bob-->>Alice: Hi Alice!
```

### Gantt Chart
```mermaid
gantt
    title Project Timeline
    dateFormat YYYY-MM-DD
    section Development
    Feature A :2024-01-01, 30d
    Feature B :after a1, 20d
```

## Technology Stack

- **Mermaid.js**: v10.6.1 (loaded from CDN)
- **Pure HTML/CSS/JavaScript**: No build process required
- **Python**: Simple HTTP server for local development

## Browser Compatibility

Works with all modern browsers:
- Chrome/Edge 88+
- Firefox 84+
- Safari 14+

## Customization

Edit `index.html` to:
- Modify the default diagram
- Add custom themes
- Change styling
- Add more examples

## License

MIT