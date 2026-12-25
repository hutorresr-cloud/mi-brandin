F=$1; OUT=$2; rm -f c.txt; for k in 0 1 2 3; do echo "file 's_${F}_$k.mp4'" >> c.txt; done
ffmpeg -v error -y -f concat -safe 0 -i c.txt -i son_$F.wav -c:v copy -c:a aac -b:a 192k -movflags +faststart -shortest $OUT; ffprobe -v 0 -show_entries stream=codec_name,width,height,duration,nb_frames -show_entries format=size,duration -of compact $OUT
