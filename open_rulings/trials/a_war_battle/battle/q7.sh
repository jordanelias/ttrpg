cd @WORK@; . ./env2.sh; H=heavy_infantry; S=spearmen; W="heavy_infantry*1*2400,spearmen*1*1200,archers*1*1000*VolleyLine,light_cavalry*1*600*Flanker"
{ for s in 0 6 12 18 24; do for a in "$H*6*500 $H*3*1000" "$S*6*500 $S*3*1000" "levy*6*500 levy*3*1000"; do echo "TAG=r5 $R5|grp.py $a 6 $s"; done; done
for s in 0 6 12; do for a in "$H*3*1000,cavalry*2*300 $H*3*1000" "$H*3*1000 $H*3*1000" "$S*3*1000 $S*3*1000" "levy*3*1000 levy*3*1000" "light_infantry*3*1000 light_infantry*3*1000" "$H*4*1000 $H*3*1000" "$W $W" "$H*2*1500 $H*3*1000" "$S*2*1500 $S*3*1000" "$S*10*70 $S*2*350" "$H*3*1000,$H*1*1000**reserve $H*4*1000"; do echo "TAG=r5 $R5|grp.py $a 6 $s"; done; done
for s in 0 6; do for a in "$S*6*1000 $S*3*1000" "$H*6*1000 $H*3*1000" "levy*3*1000 $H*3*1000"; do echo "TAG=r5 $R5|grp.py $a 6 $s"; done; done
for s in 0 4 8; do echo "TAG=r5 $R5|grp.py pike*3*1000 pike*3*1000 4 $s"; done
for s in 0 6; do echo "TAG=r5near $R5|can2.py 6 $s"; done; for s in 0 1 2 3 4 5; do echo "TAG=r5far $R5 X_ROWS=40|can2.py 1 $s"; done
echo "TAG=r5part $R5|part12.py"; } | xargs -P 4 -I{} bash -c 'IFS="|" read e a <<< "{}"; o=$(env PYTHONHASHSEED=0 $e timeout 900 python3 $a 2>&1); case $a in part*) echo "$o" >> q7part.log;; can*) echo "$o" | tail -1 >> q7can.log;; *) echo "$o" | tail -1 >> q7.log;; esac'
echo done >> q7done
