#!/bin/bash
# shot.sh NAME [clicks...]: open the HW standalone on a virtual display and grab the window.
# Each click arg is "x,y" in mm (device coords from the JSON), applied before the grab.
N=$1; shift; export DISPLAY=:98
Xvfb :98 -screen 0 1600x1000x24 >/dev/null 2>&1 & XV=$!; sleep 1
"build/${N}HW_artefacts/Release/Standalone/SW ${N} HW" >/dev/null 2>&1 & APP=$!; sleep 4
W=$(xdotool search --name "SW ${N} HW" | head -1); xdotool windowmove $W 0 0; sleep 1
eval $(xdotool getwindowgeometry --shell $W)
J=../out/$(echo $N | tr A-Z a-z)3_hw.json
for c in "$@"; do
  read x y < <(python3 -c "import json;J=json.load(open('$J'));x,y=map(float,'$c'.split(','));K=J['pxmm'];w,h=J['w']*K,J['h']*K;print(round((x-J['cx'])*K+w/2), round((J['cy']-y)*K+h/2))")
  xdotool mousemove $((X+x)) $((Y+HEIGHT-$(python3 -c "import json;J=json.load(open('$J'));print(round(J['h']*J['pxmm']))")+y)); xdotool click 1; sleep 0.5
done
sleep 1; import -window root -crop ${WIDTH}x${HEIGHT}+${X}+${Y} /tmp/claude-0/s/580681926919/scratchpad/${N}_ui.png
kill $APP $XV
