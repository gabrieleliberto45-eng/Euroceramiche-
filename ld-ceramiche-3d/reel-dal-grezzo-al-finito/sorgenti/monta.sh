# monta.sh <video>: fotogrammi in parallelo + audio
cd /tmp/claude-0/s/937815556084/scratchpad/ld/reel; v=$1
python3 suono.py $v > /dev/null; for i in 0 1 2; do PART=3/$i nice -n 3 python3 comp.py $v 1134 1080 & done; wait
ffmpeg -y -loglevel error -framerate 30 -i fr_${v}_1080/%04d.png -i a_$v.wav -c:v libx264 -preset slow -crf 17 -maxrate 18M -bufsize 30M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709 -af volume=-1.2dB -c:a aac -b:a 256k -movflags +faststart -shortest ld-reel-$v.mp4
ffprobe -v error -show_entries stream=codec_type,duration,nb_frames,width,height -of csv ld-reel-$v.mp4; ls -la ld-reel-$v.mp4
