# storm/st.sh name frames q  -> night/test/name.jpg contact sheet
n=$1; timeout 100 node vst.mjs night $n $2 ${3:-.45} 0 2>&1 | grep -v " ms$" | cut -c1-700 | head -12; rm -rf night/test/t_$n; mkdir -p night/test/t_$n; i=0; for f in $(echo $2|tr , ' '); do cp valley/stills/${n}_$f.jpg night/test/t_$n/$(printf %02d $i).jpg; i=$((i+1)); done
ffmpeg -v error -y -i night/test/t_$n/%02d.jpg -frames:v 1 -vf "scale=${4:-640}:-1,tile=${5:-3}x$(((i+${5:-3}-1)/${5:-3}))" -q:v 3 night/test/$n.jpg
