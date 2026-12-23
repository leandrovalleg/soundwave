#!/bin/bash
# rec.sh NAME SECONDS [actions...]: record the HW standalone. Actions: "c:x,y" click, "d:x,y,dy" drag knob up by dy px, "w:s" wait.
N=$1; S=$2; shift 2; export DISPLAY=:97
Xvfb :97 -screen 0 1400x1000x24 >/dev/null 2>&1 & XV=$!; sleep 1
"build/${N}HW_artefacts/Release/Standalone/SW ${N} HW" >/dev/null 2>&1 & APP=$!; sleep 4
W=$(xdotool search --name "SW ${N} HW" | head -1); xdotool windowmove $W 0 0; sleep 1
eval $(xdotool getwindowgeometry --shell $W)
J=../out/$(echo $N | tr A-Z a-z)3_hw.json
read EW EH < <(python3 -c "import json;J=json.load(open('$J'));print(round(J['w']*J['pxmm']), round(J['h']*J['pxmm']))")
OY=$((Y+HEIGHT-EH))
mm(){ python3 -c "import json;J=json.load(open('$J'));K=J['pxmm'];x,y=$1,$2;print(round((x-J['cx'])*K+J['w']*K/2)+$X, round((J['cy']-y)*K+J['h']*K/2)+$OY)"; }
ffmpeg -loglevel error -y -f x11grab -video_size ${EW}x${EH} -framerate 30 -i :97+$X,$OY -t $S -pix_fmt yuv420p -vf "scale=trunc(iw/2)*2:trunc(ih/2)*2" ../out/${N,,}_hw.mp4 & FF=$!
sleep 1
for a in "$@"; do
  case ${a%%:*} in
    c) IFS=, read x y <<< "${a#c:}"; read px py < <(mm $x $y); xdotool mousemove $px $py click 1; sleep 0.6;;
    d) IFS=, read x y dy <<< "${a#d:}"; read px py < <(mm $x $y); xdotool mousemove $px $py mousedown 1
       for i in $(seq 1 25); do xdotool mousemove_relative -- 0 $((dy/25)); sleep 0.05; done; xdotool mouseup 1; sleep 0.5;;
    w) sleep ${a#w:};;
  esac
done
wait $FF; kill $APP $XV
