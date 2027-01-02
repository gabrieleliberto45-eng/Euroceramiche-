#!/bin/bash
# finish.sh scene Name : titles, grade, encode HQ + light
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1; s=$1; n=$2
for k in 0 1 2; do node ov.js $s $k 3 & done; wait
for k in 0 1 2 3; do python3 comp.py $s $k 4 & done; wait
[ $(ls out_$s/*.jpg | wc -l) -eq 420 ] || { echo "missing frames"; exit 1; }
A="-map 0:v -map 1:a -af loudnorm=I=-14:TP=-1.5 -ar 44100 -c:a aac -b:a 256k -c:v libx264 -preset slow -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart -t 17.5"
ffmpeg -y -v error -framerate 24 -i out_$s/%04d.jpg -i m_$s.wav $A -crf 18 -maxrate 40M -bufsize 60M Reel_$n.mp4
ffmpeg -y -v error -framerate 24 -i out_$s/%04d.jpg -i m_$s.wav -vf hqdn3d=1.5:1.5:4:4 $A -crf 21 -maxrate 13M -bufsize 20M Reel_${n}_WhatsApp.mp4
ls -la Reel_$n*.mp4; ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames,width,height -of csv=p=0 Reel_$n.mp4; ffmpeg -i Reel_$n.mp4 -af volumedetect -f null - 2>&1 | grep -E "mean|max_v"
python3 -c "
from PIL import Image
m=Image.new('RGB',(2160,1152))
for i in range(18):m.paste(Image.open(f'out_$s/{min(419,6+i*24):04d}.jpg').resize((240,427)).crop((0,0,240,384)) if 0 else Image.open(f'out_$s/{min(419,6+i*24):04d}.jpg').resize((240,427)),(i%9*240,i//9*430))
m.crop((0,0,2160,860)).save('fin_$s.jpg',quality=90)"
