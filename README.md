# MCP Demo Client and Server

A simple demonstration of a Model Context Protocol (MCP) server and an interactive MCP client powered by Groq.

The server exposes two tools over Streamable HTTP:

- `hello(name)` - Returns a greeting
- `add(a, b)` - Adds two integers

The client connects to the server, lists the available tools, and starts an interactive chat session where the LLM can invoke those tools.

## Project Structure

```text
MCP/
├── client/
│   └── demo_client.py
├── server/
│   └── demo_server.py
├── requirements.txt
└── servers.json
