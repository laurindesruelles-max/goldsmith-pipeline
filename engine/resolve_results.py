"""usage: resolve.py outdir ext t0(HHMMSS UTC, today) n:jobid ... -> probes hf_<date>_<hhmmss>_<job>.<ext> in [t0-10, t0+240]s, downloads"""
import sys, datetime, urllib.request, concurrent.futures as cf, time, os
U="https://d8j0ntlcm91z4.cloudfront.net/user_3LhrXzDQGZeDXCNfJbMSIhJMEcn/"
out, ext, t0 = sys.argv[1], sys.argv[2], sys.argv[3]; pairs=[a.split(":",1) for a in sys.argv[4:]]
d0=datetime.datetime.strptime(datetime.datetime.utcnow().strftime("%Y%m%d")+t0,"%Y%m%d%H%M%S")
def head(u):
    try: urllib.request.urlopen(urllib.request.Request(u, method="HEAD"), timeout=10); return True
    except Exception: return False
def find(n, j):
    if os.path.exists(f"{out}/{n}.{ext}"): return n, "have"
    for rnd in range(6):
        cands=[d0+datetime.timedelta(seconds=s) for s in range(-10, 240)]
        urls=[U+f"hf_{c:%Y%m%d_%H%M%S}_{j}.{ext}" for c in cands]
        with cf.ThreadPoolExecutor(32) as ex:
            for u, ok in zip(urls, ex.map(head, urls)):
                if ok:
                    urllib.request.urlretrieve(u, f"{out}/{n}.{ext}"); return n, u[-60:]
        time.sleep(20)
    return n, "MISSING"
for n, j in pairs: print(*find(n, j))
