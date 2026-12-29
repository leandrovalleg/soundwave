#!/bin/bash
# Opens the standalone on a virtual display, records a short interaction video + screenshots.
OUT=../out; export DISPLAY=:99
Xvfb :99 -screen 0 1100x800x24 >/dev/null 2>&1 & XV=$!; sleep 1
"build/PulseHW_artefacts/Release/Standalone/SW Pulse HW" >/dev/null 2>&1 & APP=$!; sleep 4
W=$(xdotool search --name "SW Pulse HW" | head -1); xdotool windowmove $W 0 0; sleep 1
eval $(xdotool getwindowgeometry --shell $W)
ffmpeg -loglevel error -y -f x11grab -video_size 1100x800 -framerate 30 -i :99 -t 14 $OUT/plugin_rec.mp4 & FF=$!
# geometry -> content offset: find the 900x560 editor inside the window (standalone adds a menu bar)
oy=$((HEIGHT-560)); ox=$(( (WIDTH-900)/2 ))
c(){ xdotool mousemove $((X+ox+$1)) $((Y+oy+$2)); }
k=4.1667; P(){ python3 -c "print(round(450+($1)*$k), round(280-($2)*$k))"; }
sleep 1
read x y < <(P 84 -21); c $x $y; xdotool click 1; sleep 2.5           # PLAY
import -window root $OUT/plugin_play.png
read x y < <(P -63.5 -20); c $x $y; xdotool click 1; sleep 0.6        # pad 2 (snare)
read x y < <(P 23.5 -30); c $x $y; xdotool mousedown 1                # drag DECAY
for i in $(seq 1 20); do xdotool mousemove_relative 0 -4; sleep 0.04; done
import -window root $OUT/plugin_knob.png
for i in $(seq 1 30); do xdotool mousemove_relative 0 4; sleep 0.04; done; xdotool mouseup 1; sleep 1.5
read x y < <(P 6 -30); c $x $y; xdotool mousedown 1                   # drag TUNE
for i in $(seq 1 25); do xdotool mousemove_relative 0 -3; sleep 0.04; done; xdotool mouseup 1
sleep 2.5
read x y < <(P 84 -42); c $x $y; xdotool click 1; sleep 1             # STOP
wait $FF; kill $APP $XV
