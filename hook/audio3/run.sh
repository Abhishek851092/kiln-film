# mix, encode, check. usage: run.sh [lines]
python hook/audio3/mix3.py $1 | grep -v "^stems" ; D=hook/audio3/; [ -n "$1" ] && D=hook/audio3/alt/
ffmpeg -v error -y -i $D/master.wav -c:a aac -b:a 320k $D/film.m4a; ffmpeg -v error -y -i $D/master.wav -c:a aac -b:a 192k $D/phone.m4a
python hook/audio3/check3.py $D/film.m4a $1
