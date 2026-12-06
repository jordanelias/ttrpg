until grep -q "^wall" arms.out && grep -q "ALL neutralised" why.out; do sleep 10; done; echo done
