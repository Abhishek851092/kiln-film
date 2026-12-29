# bash enc.sh : encode in two halves, join, add audio
V="-c:v libx264 -preset faster -crf 16 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -g 60"
F="scale=in_range=pc:out_range=tv:out_color_matrix=bt709"
ffmpeg -v error -y -framerate 30 -start_number 0 -i frames/hd2/%05d.jpg -frames:v 3735 -vf $F $V out/h1.mp4 &
ffmpeg -v error -y -framerate 30 -start_number 3735 -i frames/hd2/%05d.jpg -frames:v 3735 -vf $F $V out/h2.mp4 & wait
printf "file 'h1.mp4'\nfile 'h2.mp4'\n" > out/h.txt
ffmpeg -v error -y -f concat -safe 0 -i out/h.txt -i tr/master.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -t 249 -movflags +faststart ../KILN_Trailer_1080p.mp4
ls -la ../KILN_Trailer_1080p.mp4
