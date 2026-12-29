# vreview.sh <round> [ids] : full-size final-quality stills into valley/review/r<round>
cd /c/Users/abhis/Videos/Captures/kiln_film; IDS=${2:-8,45,95,130,185,215,255,300,340,430,490,550,590,630,680,725,770,815,850,890,920,975,1010,1060,1120,1170,1210,1270,1320,1375,1430,1480,1510,1550,1600,1740}; D=valley/review/r$1; mkdir -p $D
timeout 170 node vst.mjs vfilm60 rv$1 $IDS "1&n=2.67" ${3:-0} | cut -c1-600; mv valley/stills/rv$1_*.jpg $D/; ls $D | wc -l
