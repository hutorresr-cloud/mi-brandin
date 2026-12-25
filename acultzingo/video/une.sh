f=$1; D=$2; O=$3; for k in 0 1 2 3; do echo "file 's_${f}_$k.mp4'"; done > c_$f.txt
ffmpeg -v error -y -f concat -safe 0 -i c_$f.txt -i a_$f.wav -map 0:v -map 1:a -c:v copy -af apad -t $D -c:a aac -b:a 192k -movflags +faststart "$O"
ffprobe -v error -count_packets -show_entries stream=codec_name,width,height,nb_read_packets,duration -of csv "$O"; ls -la "$O"
ffmpeg -v error -i "$O" -f null - && echo decodifica; ffmpeg -hide_banner -i "$O" -vf blackdetect=d=0.5:pix_th=0.05 -an -f null - 2>&1 | grep black_start
