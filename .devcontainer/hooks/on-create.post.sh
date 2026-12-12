#!/usr/bin/env bash
# Sourced by .devcontainer/on-create.sh after it fixes the ownership of the template's own volumes.

# Docker creates the pi config bind mount point ~/.pi/agent (declared in
# .devcontainer/project-feature/devcontainer-feature.json) and its parent ~/.pi as root.
if [[ -e /home/vscode/.pi ]]; then
    print_info "Fixing ownership of ~/.pi (pi config bind mount)..."
    sudo find /home/vscode/.pi \( ! -user vscode -o ! -group vscode \) -exec chown -h vscode:vscode {} +
fi
