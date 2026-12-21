# Smallest Log Timing Extractor: sum every took=<n>ms value on stdin (Decimal-exact, stdin bytes).
import sys,re
from decimal import*
getcontext().prec=999
s=Decimal(0)
for x in re.findall(rb'took=([+-]?(?:\d+\.?\d*|\.\d+)(?:e[+-]?\d+)?)ms',sys.stdin.buffer.read()):s+=Decimal(x.decode())
print(format(s.normalize(),'f'))
