cd /tmp/claude-0/s/937815556084/scratchpad/ld/reel; v=$1; d=fre_${v}_1080; rm -rf $d; mkdir $d
L=$([ $v = vasca ] && echo 371 || echo 368)
for i in $(seq 0 $L); do f=$(printf %04d $i).png; ln -s ../fr_${v}_1080/$f $d/$f; done
FIRMA=firmaeuro MARCA=e nice -n 3 python3 comp.py $v 1134 1080
ffmpeg -y -loglevel error -framerate 30 -i $d/%04d.png -i a_$v.wav -c:v libx264 -preset slow -crf 17 -maxrate 18M -bufsize 30M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709 -af volume=-1.2dB -c:a aac -b:a 256k -movflags +faststart -shortest euroceramiche-grezzo-$v.mp4
echo $v $(ffprobe -v error -show_entries stream=nb_frames,duration -of csv=p=0 euroceramiche-grezzo-$v.mp4) $(ffmpeg -hide_banner -i euroceramiche-grezzo-$v.mp4 -af volumedetect -f null - 2>&1 | grep -o "max_volume.*")
