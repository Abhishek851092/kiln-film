# V4 voice preview: three shots with the new Gemini voices and mouths built from that audio. 0.2 s fade through black between shots.
set -e; cd /c/Users/abhis/Videos/Captures/kiln_film
O=../KILN_Hook_V4_voice_preview; i=0; L=""
for w in "26.633 30.100" "36.033 38.467" "72.967 76.067"; do set -- $w
  s=$(python -c "print(round($1*30))"); n=$(python -c "print(round(($2-$1)*30))"); d=$(python -c "print(round($n/30,3))"); fo=$(python -c "print(round($n/30-.08,3))")
  ffmpeg -v error -y -framerate 30 -start_number $s -i hook/film4/%05d.jpg -ss $(python -c "print($s/30)") -t $d -i hook/audio4/mix/master.wav -frames:v $n \
   -vf "fade=in:0:6,fade=out:$((n-3)):3,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -af "afade=in:d=0.12,afade=out:st=$fo:d=0.08" \
   -c:v libx264 -crf 16 -preset medium -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a pcm_s24le -ar 48000 hook/audio4/pv_$i.mov
  L="$L -i hook/audio4/pv_$i.mov"; i=$((i+1)); done
ffmpeg -v error -y $L -filter_complex "[0:v][0:a][1:v][1:a][2:v][2:a]concat=n=3:v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -crf 16 -preset medium -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 320k -movflags +faststart $O.mp4
ffprobe -v error -show_entries format=duration:stream=codec_type,width,height,nb_frames -of csv=p=0 $O.mp4; ls -la $O.mp4
