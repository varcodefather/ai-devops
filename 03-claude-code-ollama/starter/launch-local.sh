#!/usr/bin/env bash
set -euo pipefail

CLAUDE_CODE_MAX_CONTEXT_TOKENS=65536 \
ANTHROPIC_BASE_URL="${OLLAMA_ENDPOINT:-http://127.0.0.1:11434}" \
ANTHROPIC_AUTH_TOKEN=ollama \
ANTHROPIC_API_KEY=ollama \
claude --bare --model "${OLLAMA_MODEL:-qwen3.5:4b}" \
  --permission-mode manual \
  --strict-mcp-config --mcp-config '{"mcpServers":{}}'
