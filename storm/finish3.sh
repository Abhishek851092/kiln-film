cd /c/Users/abhis/Videos/Captures/kiln_film; O=/c/Users/abhis/Videos/Captures/KILN_Storm_30s_v3.mp4
n=$(ls storm/film3 | grep -c jpg$); echo frames $n; [ $n = 900 ] || exit 1
ffmpeg -v error -y -framerate 30 -i storm/film3/%05d.jpg -i storm/a/master.wav -vf "scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,fade=out:st=29.6:d=0.4" -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 320k -t 30 -movflags +faststart $O
ffmpeg -v error -y -i $O -vf scale=1280:-2 -c:v libx264 -preset fast -crf 21 -c:a aac -b:a 192k -movflags +faststart ${O%.mp4}_phone.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 $O
ffmpeg -nostats -i $O -vf "scale=480:-1,freezedetect=n=-62dB:d=0.5,blackdetect=d=0.2" -af ebur128=peak=true -f null - 2>&1 | tr "\r" "\n" | grep -E "freeze_start|black_start|^ +I:|^ +Peak:"
ls -la ${O%.mp4}*.mp4
