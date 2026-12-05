## what MCP is, in one sentence of your own.

MCP - Model Context Protocal. is a open source standard for AI applications to connect to external systems. like giving ai passport to access data, tools, content, etc

## host vs client vs server, a few words each.

Role Plain meaning In your case
Host the AI app you use Claude Code in VS Code
Client the connector inside the host, one per server the part of Claude Code holding that link
Server the program that offers data or actions something you could write for Personal-Finance

## one way an MCP server could connect to Personal-Finance (what it would expose).

A local MCP server (stdio) could expose api keys, csv files, agent.md as a resource, and a tool that , so I could ask "?"

Tool: get_spending(category_id, month), which runs SUM(amount) on transactions for that category and month,
so I could ask "How much did I spend on Dining Out in Sep 2026?" → 1848.24.
Resource: finance://transactions/today, which gives the AI today's transactions to read.
