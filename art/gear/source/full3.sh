# render every model at full quality, 2 at a time
echo $1 | tr , '\n' | nice -n 5 xargs -P2 -I{} sh -c '../v/bin/python build.py {} full > log_{}.txt 2>&1; echo {} >> done.txt'
