# SRSL SS2026 - Dev Container
# All-in-one development environment for the course

FROM mcr.microsoft.com/devcontainers/python:1-3.12-bookworm

# Fix stale yarn repo key issue in base image
RUN rm -f /etc/apt/sources.list.d/yarn.list 2>/dev/null || true

# Install system dependencies
# - build-essential, curl, git: basics
# - libsndfile1, ffmpeg: required by librosa / soundfile / torchaudio (audio I/O)
# - libgomp1: OpenMP runtime required by some torch ops
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
    git \
    libsndfile1 \
    ffmpeg \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

# Install uv for root (needed for initial setup)
RUN curl -LsSf https://astral.sh/uv/install.sh | sh
ENV PATH="/root/.local/bin:${PATH}"

# Switch to vscode user for remaining setup
USER vscode
WORKDIR /home/vscode

# Install uv for vscode user
RUN curl -LsSf https://astral.sh/uv/install.sh | sh
ENV PATH="/home/vscode/.local/bin:${PATH}"

# Default command
CMD ["sleep", "infinity"]
