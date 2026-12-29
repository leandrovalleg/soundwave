#!/bin/bash
# Opens the standalone on a virtual display, records a short interaction video + screenshots.
OUT=../out; export DISPLAY=:99
Xvfb :99 -screen 0 1100x800x24 >/dev/null 2>&1 & XV=$!; sleep 1
"build/EchoHW_artefacts/Release/Standalone/SW Echo HW" >/dev/null 2>&1 & APP=$!; sleep 4
W=$(xdotool search --name "SW Echo HW" | head -1); xdotool windowmove $W 0 0; sleep 1
eval $(xdotool getwindowgeometry --shell $W)
ffmpeg -loglevel error -y -f x11grab -video_size 1100x800 -framerate 30 -i :99 -t 14 $OUT/echo_rec.mp4 & FF=$!
oy=$((HEIGHT-560)); ox=$(( (WIDTH-900)/2 ))
c(){ xdotool mousemove $((X+ox+$1)) $((Y+oy+$2)); }
k=4.1667; P(){ python3 -c "print(round(450+($1)*$k), round(280-($2)*$k))"; }
sleep 2.3; import -window root $OUT/echo_plugin.png
read x y < <(P -62.5 -30); c $x $y; xdotool mousedown 1                # drag FEEDBACK up
for i in $(seq 1 20); do xdotool mousemove_relative 0 -3; sleep 0.04; done; xdotool mouseup 1; sleep 2
read x y < <(P 58 -42); c $x $y; xdotool click 1; sleep 2.5            # 1/16
import -window root $OUT/echo_plugin2.png
read x y < <(P 84 -21); c $x $y; xdotool click 1; sleep 1              # P-P off
read x y < <(P -80 -30); c $x $y; xdotool mousedown 1                  # drag TIME (goes FREE)
for i in $(seq 1 25); do xdotool mousemove_relative 0 -3; sleep 0.04; done; xdotool mouseup 1
sleep 3
wait $FF; kill $APP $XV
