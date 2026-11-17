#!/bin/bash
# Post-create script for SRSL dev container

echo "Setting up Speech Recognition and Sequence Learning development environment..."

# Ensure uv is available
export PATH="$HOME/.local/bin:$PATH"

# Get the workspace folder: VS Code mounts the repo under /workspaces/<repo-name>.
# We pick the first subdirectory that contains pyproject.toml.
WORKSPACE=""
for d in /workspaces/*/; do
    if [ -f "${d}pyproject.toml" ]; then
        WORKSPACE="${d%/}"
        break
    fi
done
if [ -z "$WORKSPACE" ]; then
    echo "WARNING: Could not find a workspace directory with pyproject.toml under /workspaces/"
    ls -la /workspaces/ 2>/dev/null || true
fi

# Sync dependencies if pyproject.toml exists in workspace
if [ -n "$WORKSPACE" ] && [ -f "$WORKSPACE/pyproject.toml" ]; then
    echo "Syncing project dependencies..."
    cd "$WORKSPACE"
    uv sync || echo "Note: uv sync had issues, you may need to run it manually"
else
    echo "No pyproject.toml found in $WORKSPACE"
    echo "Available directories:"
    ls -la /workspaces/ 2>/dev/null || true
fi

# Test Ollama connection
echo ""
echo "Testing Ollama connection..."
if curl -s http://host.docker.internal:11434/api/tags > /dev/null 2>&1; then
    echo "Ollama is accessible on host machine!"
    echo "Available models:"
    curl -s http://host.docker.internal:11434/api/tags | python3 -c "import sys,json; models=json.load(sys.stdin).get('models',[]); print('\n'.join(['  - '+m['name'] for m in models]) if models else '  No models found. Run: ollama pull qwen3:30b')"
else
    echo "NOTE: Cannot connect to Ollama on host machine."
    echo "Make sure Ollama is running on your host: ollama serve"
fi

echo ""
echo "=========================================="
echo "Development environment is ready!"
echo ""
echo "Quick start:"
echo "  uv sync                     # Install dependencies"
echo "  uv run jupyter notebook     # Start Jupyter"
echo ""
echo "Ollama runs on your host machine, not in the container."
echo "Make sure 'ollama serve' is running on your host."
echo "=========================================="
