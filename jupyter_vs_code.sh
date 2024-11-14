#!/bin/sh

# Start JupyterLab without opening in the browser
jupyter lab --ip=0.0.0.0 --port=19191 --no-browser &

# Wait a few seconds for JupyterLab to start up
sleep 5

# Open VS Code in the current directory
code .
