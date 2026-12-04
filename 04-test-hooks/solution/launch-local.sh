#!/usr/bin/env bash
set -euo pipefail

env -u ANTHROPIC_API_KEY \
CLAUDE_CODE_MAX_CONTEXT_TOKENS=65536 \
ANTHROPIC_BASE_URL="${OLLAMA_ENDPOINT:-http://127.0.0.1:11434}" \
ANTHROPIC_AUTH_TOKEN=ollama \
claude --model "${OLLAMA_MODEL:-qwen-devops}" \
  --setting-sources project --permission-mode manual \
  --strict-mcp-config --mcp-config '{"mcpServers":{}}'
