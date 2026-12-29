# sheet.sh name f1,f2,...  -> 2 browsers in parallel, low-res sheet
cd /c/Users/abhis/Videos/Captures/kiln_film; n=$1; ids=$2; q=${3:-.5}; rm -f stills/${n}_*.jpg
a=$(echo $ids | tr , '\n' | awk 'NR%2==1' | paste -sd,); b=$(echo $ids | tr , '\n' | awk 'NR%2==0' | paste -sd,)
timeout 110 node stills.mjs film $n $a $q & sleep 2; [ -n "$b" ] && timeout 110 node stills.mjs film $n $b $q & wait
i=0; for f in $(echo $ids | tr , ' '); do [ -f stills/${n}_$f.jpg ] && cp stills/${n}_$f.jpg stills/${n}_s_$(printf %02d $i).jpg; i=$((i+1)); done
ffmpeg -v error -y -i stills/${n}_s_%02d.jpg -vf "scale=640:-1,tile=3x5" -frames:v 1 -q:v 3 stills/${n}_sheet.jpg
