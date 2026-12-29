n=$1; F=490,520,580,610,640,730,790,$(seq -s, 850 30 1630 | tr -d ' '); timeout 100 node vst.mjs kitchen $n $F .8 0 2>&1 | grep -v " ms$" | cut -c1-500 | head; mkdir -p kit/l; rm -f kit/l/*; i=0; for f in $(echo $F|tr , ' '); do cp valley/stills/${n}_$f.jpg kit/l/$(printf %02d $i).jpg; i=$((i+1)); done
ffmpeg -v error -y -start_number 7 -i kit/l/%02d.jpg -frames:v 1 -vf "crop=ih*.62:ih*.46:(iw-ih*.62)/2:ih*.38,scale=250:-1,tile=9x3" -q:v 2 kit/${n}_l.jpg
ffmpeg -v error -y -i kit/l/%02d.jpg -frames:v 1 -vf "select='lt(n,7)',crop=ih:ih,scale=420:-1,tile=4x2" -q:v 2 kit/${n}_m.jpg
