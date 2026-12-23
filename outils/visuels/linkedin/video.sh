#!/bin/sh
# Convertit les GIF en vidéos MP4 (deux passages), si LinkedIn n'anime pas le GIF.
cd "$(dirname "$0")/images" || exit 1
for f in *.gif; do ffmpeg -v error -y -stream_loop 1 -i "$f" -vf "fps=20,format=yuv420p" -c:v libx264 -crf 16 -movflags +faststart "${f%.gif}.mp4"; done
