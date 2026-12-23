#!/bin/bash
# final mux: rendered picture + mastered mix (AAC 192k, faststart)
V=output/tv_tax_render.mp4; SZ=$(stat -c %s $V)
if [ $SZ -gt 90000000 ]; then VC="-c:v libx264 -preset medium -b:v 2600k -maxrate 6000k -bufsize 9000k -pix_fmt yuv420p"; else VC="-c:v copy"; fi
ffmpeg -v error -y -i $V -i output/mix.wav -map 0:v -map 1:a $VC -c:a aac -b:a 192k -ar 48000 -t 242.5 -movflags +faststart output/tv_tax.mp4
