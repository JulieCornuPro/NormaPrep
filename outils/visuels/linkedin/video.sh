#!/bin/sh
# Convertit les GIF en vidéos MP4 (deux passages), si LinkedIn n'anime pas le GIF.
# Usage : video.sh [préfixe…]   par exemple « video.sh 05 07 » ; sans argument, toutes les images.
cd "$(dirname "$0")/images" || exit 1
[ $# -eq 0 ] && set -- ""
for p in "$@"; do for f in "$p"*.gif; do ffmpeg -v error -y -stream_loop 1 -i "$f" -vf "fps=20,format=yuv420p" -c:v libx264 -crf 16 -movflags +faststart "${f%.gif}.mp4"; done; done
