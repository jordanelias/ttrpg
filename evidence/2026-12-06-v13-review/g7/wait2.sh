until grep -q "^wall" arms2.out && grep -q "^wall" feint2.out; do sleep 10; done; echo done
