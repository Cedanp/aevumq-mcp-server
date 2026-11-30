# AevumQ Autonomous Alpha & RWA MCP Server

Servidor oficial **Model Context Protocol (MCP)** da **AevumQ ASI V5**, conectando agentes autônomos (Claude Desktop, Cursor, Windsurf, OpenAI Agents) diretamente aos sinais quantitativos 24/7 de **Ações EUA**, **Tokenização RWA (Ondo, xStocks, Treasuries)**, **Fluxo de Baleias SEC EDGAR** e **Catalisadores Macro**.

## Instalação Rápida (Smithery / Local)

1. Obtenha sua chave `aevq_live_...` em [aevumq.vercel.app](https://vercel.app).
2. Configure no seu cliente MCP:

```json
{
  "mcpServers": {
    "aevumq-alpha": {
      "command": "python3",
      "args": ["mcp_alpha_server.py"],
      "env": {
        "AEVUMQ_LICENSE_KEY": "aevq_live_SUA_CHAVE_AQUI"
      }
    }
  }
}
```
