#!/bin/bash
export SCREEN=$1
Xvfb :$SCREEN -screen 0 1024x768x16 &
export DISPLAY=:$SCREEN
fluxbox -log /logs/fluxbox_${SCREEN}.log &
x11vnc -display :${SCREEN} -rfbport 590${SCREEN} -passwd 123456 -forever -shared -o x11vnc_${SCREEN}.log &
/opt/novnc/utils/launch.sh --vnc localhost:590${SCREEN} --listen 1808${SCREEN} > /logs/launch_${SCREEN}.log 2>&1 &
