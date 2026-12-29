# dbg.sh name ids q [cam json] tile
cd /c/Users/abhis/Videos/Captures/kiln_film; timeout 100 node vst.mjs vfilm $1 $2 "$3" 0 2>&1 | cut -c1-900 | tail -12
