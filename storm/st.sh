# storm/st.sh name frames q  -> storm/test/name.jpg contact sheet
n=$1; timeout 100 node vst.mjs storm $n $2 ${3:-.45} 0 2>&1 | grep -v " ms$" | cut -c1-700 | head -12; rm -rf storm/test/t_$n; mkdir -p storm/test/t_$n; i=0; for f in $(echo $2|tr , ' '); do cp valley/stills/${n}_$f.jpg storm/test/t_$n/$(printf %02d $i).jpg; i=$((i+1)); done
ffmpeg -v error -y -i storm/test/t_$n/%02d.jpg -frames:v 1 -vf "scale=${4:-640}:-1,tile=${5:-3}x$(((i+${5:-3}-1)/${5:-3}))" -q:v 3 storm/test/$n.jpg
