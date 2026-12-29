# vsheet.sh name f1,f2.. q
cd /c/Users/abhis/Videos/Captures/kiln_film; n=$1; rm -f valley/stills/${n}_*.jpg; timeout 170 node vst.mjs vfilm60 $n $2 ${3:-.5} 0 2>&1 | cut -c1-900 | tail -${4:-14}
i=0; for f in $(echo $2 | tr , ' '); do cp valley/stills/${n}_$f.jpg valley/stills/${n}_s_$(printf %02d $i).jpg; i=$((i+1)); done
ffmpeg -v error -y -i valley/stills/${n}_s_%02d.jpg -vf "scale=960:-1,tile=2x$(((i+1)/2))" -frames:v 1 -q:v 3 valley/stills/${n}_sheet.jpg
