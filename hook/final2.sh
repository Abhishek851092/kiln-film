set -e
F=../KILN_Hook_Intro_V2
ffmpeg -v error -y -framerate 30 -i hook/film2/%05d.jpg -i hook/a/master.wav -filter_complex "[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,split[a][b];[b]scale=1280:-2:flags=lanczos[c]" \
 -map "[a]" -map 1:a -c:v libx264 -preset medium -crf 16 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 320k -movflags +faststart -t 98.667 $F.mp4 \
 -map "[c]" -map 1:a -c:v libx264 -preset medium -crf 23 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -movflags +faststart -t 98.667 ${F}_phone.mp4
ls -la $F*.mp4; ffprobe -v error -show_entries stream=codec_type,width,height,duration,nb_frames -of csv=p=0 $F.mp4
