#!/bin/bash
# run_one.sh <case folder> <version> <binary>: runs in node-local memory, keeps energies, cell, barostat velocities
src=$1; v=$2; bin=$3; out=$PWD/$src/$v; mkdir -p $out; [ -f $out/done ] && exit 0
ulimit -v 12000000  # 12 GB: a cell that explodes must not fill the memory of the node
w=$(mktemp -d ${LOCALWORK:-/dev/shm}/barosym_XXXXXX); cp $src/run.inp $w; cd $w
nice -n 10 $bin -i run.inp -o run.out > run.stdout 2>&1; echo "exit code $?" > $out/exit_code
python3 -I - > $out/barostat_velocities.dat <<'P'
import glob,re
def grab(t,name):
    m=re.search(r"&BAROSTAT\b.*?&"+name+r"\n(.*?)&END "+name,t,re.S)
    return [float(x) for x in m.group(1).replace("\\\n"," ").split()]
print("# step, v(xx xy xz yx yy yz zx zy zz) in a.u., mass in a.u.")
for f in sorted(glob.glob("run-1_*.restart"),key=lambda s:int(re.findall(r"_(\d+)\.restart",s)[0])):
    t=open(f).read(); print(re.findall(r"_(\d+)\.restart",f)[0],*["%.12e"%x for x in grab(t,"VELOCITY")],"%.6e"%grab(t,"MASS")[0])
P
grep -v "ENERGY| Total FORCE_EVAL" run.out | tail -60 > $out/run_tail.out; grep -A8 "ABORT\|WARNING" run.out > $out/messages.txt
cp run-1.ener run-1.bener run-1.cell $out/; rm -rf "$w"; touch $out/done
