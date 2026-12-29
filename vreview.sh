# vreview.sh <round> [ids] : full-size final-quality stills into valley/review/r<round>
cd /c/Users/abhis/Videos/Captures/kiln_film; IDS=${2:-20,120,175,245,275,305,350,390,420,465,490,535,562,585,612,650,700,750,800,870}; D=valley/review/r$1; mkdir -p $D
timeout 170 node vst.mjs vfilm rv$1 $IDS "1&n=2.67" ${3:-0} | cut -c1-600; mv valley/stills/rv$1_*.jpg $D/; ls $D | wc -l
