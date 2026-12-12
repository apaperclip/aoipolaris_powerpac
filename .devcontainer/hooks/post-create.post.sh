#!/usr/bin/env bash
# Sourced by .devcontainer/post-create.sh after the project setup.

# pi coding agent (https://www.npmjs.com/package/@earendil-works/pi-coding-agent); its config is bound from the
# host folder ~/pi/library at ~/.pi/agent.
print_info "Installing the pi coding agent..."
npm install --global --ignore-scripts @earendil-works/pi-coding-agent || echo "⚠ pi install failed; run: npm install -g @earendil-works/pi-coding-agent" >&2
