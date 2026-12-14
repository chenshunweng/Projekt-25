#!/bin/bash
# C03 — run with bash render.sh preview.webp in an empty directory.
set -eu
src=${1:?Supply the approved portrait preview}
for v in A B; do
  test ! -e "$v.mp4" || exit 1
done
serif=$(fc-match -f '%{file}' serif)
sans=$(fc-match -f '%{file}' sans)
for v in A B; do
  d=0
  if [ "$v" = B ]; then d=1; fi
  ffmpeg -v error -stream_loop -1 -r 24 -i "$src" -filter_complex "
  [0:v]split=3[p][q][r];
  color=c=0xe6ded0:s=1080x1920:r=24[wall];
  [p]scale=600:900,pad=680:980:40:40:white,pad=702:1002:11:11:0x352c27[fr];
  [wall]drawbox=x=203:y=268:w=702:h=1002:c=0xcabdab:t=fill[bg];
  [bg][fr]overlay=189:250[room];
  [q]scale=1080:1620,pad=1080:1920:0:150:0x171715[full];
  [r]scale=1920:2880,crop=1080:1920:420:120[detail];
  [room][detail]overlay=enable='lt(t,3)*eq($d,1)'[first];
  [first][full]overlay=enable='gte(t,3)*lt(t,6)',
  drawbox=x=0:y=1330:w=1080:h=480:c=0x171715:t=fill,
  drawtext=fontfile=$sans:text='BERLIN    /    01':fontsize=30:fontcolor=0xd7b18b:x=(w-tw)/2:y=1400,
  drawtext=fontfile=$serif:text='The Long Avenue':fontsize=78:fontcolor=white:x=(w-tw)/2:y=1470:enable='lt(t,6)',
  drawtext=fontfile=$serif:text='Wohnzimmer oder Flur?':fontsize=65:fontcolor=white:x=(w-tw)/2:y=1480:enable='gte(t,6)',
  drawtext=fontfile=$sans:text='chenshunweng':fontsize=35:fontcolor=white:x=(w-tw)/2:y=1620" -frames:v 240 -map_metadata -1 -an -c:v libx264 -threads 4 -preset veryfast -crf 16 -g 72 -sc_threshold 0 -pix_fmt yuv420p -movflags +faststart "$v.mp4"
done