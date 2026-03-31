#!/bin/bash

echo "Initializing Cerberus Penthouse AI OS..."
sleep 1

# Check dependencies
if ! command -v python3 &> /dev/null
then
    echo "Error: Python3 is required but not found."
    exit 1
fi

echo "[BOOT] Starting System Services..."
echo "[BOOT] Mounting Semantic File System..."
echo "[BOOT] Initializing Security Sentinel..."
echo "[BOOT] Warming up Cerebrum AI Core..."

sleep 1

echo "[BOOT] Starting AI Desktop Environment (ADX) Gateway..."
python3 services/web_gateway.py &
sleep 2

# Start the unified shell
python3 interface/cli/shell.py
