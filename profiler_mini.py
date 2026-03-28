#!/usr/bin/env python3
"""Minimal function profiler."""
import sys,time,functools
from collections import defaultdict
_stats=defaultdict(lambda:{"calls":0,"total":0,"min":float('inf'),"max":0})
def profile(fn):
    @functools.wraps(fn)
    def wrapper(*args,**kwargs):
        start=time.perf_counter()
        result=fn(*args,**kwargs)
        elapsed=time.perf_counter()-start
        s=_stats[fn.__name__];s["calls"]+=1;s["total"]+=elapsed
        s["min"]=min(s["min"],elapsed);s["max"]=max(s["max"],elapsed)
        return result
    return wrapper
def report():
    print(f"\n{'Function':<20} {'Calls':>6} {'Total':>10} {'Avg':>10} {'Min':>10} {'Max':>10}")
    print("-"*70)
    for name,s in sorted(_stats.items(),key=lambda x:-x[1]["total"]):
        avg=s["total"]/s["calls"]
        print(f"{name:<20} {s['calls']:6d} {s['total']:9.4f}s {avg:9.6f}s {s['min']:9.6f}s {s['max']:9.6f}s")
@profile
def fibonacci(n):
    if n<2: return n
    a,b=0,1
    for _ in range(n-1): a,b=b,a+b
    return b
@profile
def sort_data(n):
    import random;data=[random.random() for _ in range(n)];return sorted(data)
@profile
def string_ops(n):
    return ''.join(chr(65+(i%26)) for i in range(n))
def main():
    for _ in range(100): fibonacci(1000)
    for _ in range(20): sort_data(10000)
    for _ in range(50): string_ops(5000)
    report()
if __name__=="__main__": main()
