n=$1; q=$2; F=$(seq -s, 490 30 ${3:-1110}); timeout 105 node vst.mjs kitchen $n $F $q 0 2>&1 | grep -v " ms$" | cut -c1-600 | head -20; mkdir -p kit/e; i=0; for f in $(echo $F|tr , ' '); do cp valley/stills/${n}_$f.jpg kit/e/${n}_$(printf %02d $i).jpg; i=$((i+1)); done
ffmpeg -v error -y -i kit/e/${n}_%02d.jpg -frames:v 1 -vf "select='lt(n,12)',crop=ih*1.12:ih,scale=640:-1,tile=4x3" -q:v 2 kit/${n}_moods.jpg
ffmpeg -v error -y -start_number 12 -i kit/e/${n}_%02d.jpg -frames:v 1 -vf "crop=ih*.62:ih*.42:iw*.36:ih*.52,scale=420:-1,tile=5x2" -q:v 2 kit/${n}_mouths.jpg
