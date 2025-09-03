# Knowledge Base MCP Server + Slack Bot

This project implements a **Knowledge Base system** using:

- **MCP server** (Python + Flask) with full-text search (Whoosh)
- **Slack bot** integration (Slack Bolt) for querying the knowledge base
- **Redis** for storing per-user last search results
- Expanded dummy documentation files in Markdown format

## Setup Instructions

1. Clone the repository
   ```bash
   git clone <your-github-repo-url>
   cd Hands-on-MCP
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Start Redis
   ```bash
   redis-server
   ```

4. Run MCP server
   ```bash
   python mcp_server.py
   ```

5. Set Slack tokens in `slack_bot.py` and run
   ```bash
   python slack_bot.py
   ```

## Usage in Slack

- Search docs: `search <query>`
- Get full content: `get <doc number>`
