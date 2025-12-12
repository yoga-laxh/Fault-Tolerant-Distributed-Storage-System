#!/bin/bash

echo "Starting 3 storage nodes..."

gnome-terminal -- bash -c "uvicorn node.server:app --host 127.0.0.1 --port 8001 --log-level warning"
gnome-terminal -- bash -c "uvicorn node.server:app --host 127.0.0.1 --port 8002 --log-level warning"
gnome-terminal -- bash -c "uvicorn node.server:app --host 127.0.0.1 --port 8003 --log-level warning"
