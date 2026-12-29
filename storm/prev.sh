# small moving preview with sound: storm/prev.sh name [from] [to]
cd /c/Users/abhis/Videos/Captures/kiln_film; d=storm/$1; a=${2:-0}; b=${3:-900}; python storm/build.py; npx esbuild src/storm.js --bundle --outfile=out/storm.bundle.js --log-level=error --loader:.json=json; echo '<body style="margin:0"><script src="storm.bundle.js"></script>' > out/storm.html
for k in 1 2 3 4; do MINB=20000 node storm/rd.mjs $d .45 .5 0 1 $a $b && break; sleep 3; done
ffmpeg -v error -y -framerate 30 -start_number $a -i $d/%05d.jpg -ss $(python -c "print($a/30)") -i storm/a/master.wav -frames:v $((b-a)) -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac -shortest storm/$1.mp4; ls -la storm/$1.mp4
