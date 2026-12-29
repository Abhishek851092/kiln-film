# waits up to 170 s until a folder has n files matching a pattern
for i in $(seq 34); do [ $(ls hook/audio3/takes/$1 2>/dev/null | wc -l) -ge $2 ] && break; sleep 5; done; ls hook/audio3/takes/$1 2>/dev/null | wc -l
