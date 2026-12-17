#!/bin/bash
# Mide las pistas y extrae los seis fotogramas solicitados, sin recodificar el original.
set -e
v=ala-delta-vortices-9x16-v100.mp4
mkdir -p frames
md5sum "$v"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration,nb_frames,sample_rate,channels:format=duration "$v"
ffmpeg -hide_banner -i "$v" -vn -af volumedetect -f null - 2>&1 | grep -E 'mean_volume|max_volume'
for t in 0 6 22 30 39 43.5; do
    ffmpeg -loglevel error -y -ss "$t" -i "$v" -frames:v 1 "frames/$t.png"
done
montage frames/{0,6,22,30,39,43.5}.png -tile 3x2 -geometry 320x569+2+2 frames/revision.jpg
