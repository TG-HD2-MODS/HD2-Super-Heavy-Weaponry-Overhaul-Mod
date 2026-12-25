for n in $(echo $1 | tr , ' '); do nice -n 15 ../v/bin/python build.py $n full > log_$n.txt 2>&1; grep -E "total|Error" log_$n.txt; done
