#!/bin/zsh
cd /Users/tom/code
S=notes/review/scratch/area4c
for s in "$@"; do
  name=${s%% *}
  echo "start $s $(date)" >> $S/progress.txt
  perl -e 'alarm 900; exec @ARGV' python3 studies/$name.py ${=s#$name} > $S/out_$name.txt 2>&1
  echo "done $s rc=$? $(date)" >> $S/progress.txt
done
