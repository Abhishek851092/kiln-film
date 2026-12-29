# hook/st.sh entry name frames(seconds list) q width cols -> hook/t/name.jpg
cd /c/Users/abhis/Videos/Captures/kiln_film; n=$2; L=$(python -c "print(','.join(str(round(float(x)*30)) for x in '$3'.split(',')))"); timeout 170 node vst.mjs $1 $n $L ${4:-.5} 0 2>&1 | grep -v " ms$" | cut -c1-900 | head -12; i=0; rm -rf hook/t/_$n; mkdir -p hook/t/_$n; for f in ${L//,/ }; do cp valley/stills/${n}_$f.jpg hook/t/_$n/$(printf %02d $i).jpg; i=$((i+1)); done
ffmpeg -v error -y -i hook/t/_$n/%02d.jpg -frames:v 1 -vf "scale=${5:-560}:-1,tile=${6:-3}x$(((i+${6:-3}-1)/${6:-3}))" -q:v 3 hook/t/$n.jpg
