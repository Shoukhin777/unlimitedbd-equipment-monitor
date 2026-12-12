# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=2**64-1):
    if isinstance(x,str) and re.fullmatch(r"[0-9]{1,20}",x):x=int(x)
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit or "\x00" in x:raise ValueError("invalid text")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
import http.client,ssl,time
from urllib.parse import urlsplit
def plan(d):
    out={};seen=set()
    for x in rows(d["devices"],32):
        i=ident(x["id"]);u=text(x["origin"],1000);p=urlsplit(u);route=text(x["path"],200)
        if i in seen or p.scheme!="https" or not p.hostname or p.username is not None or p.password is not None or p.path not in ("","/") or p.query or p.fragment or not re.fullmatch(r"/[A-Za-z0-9_/-]{0,199}",route) or route.startswith("//") or any(ord(c)<=32 for c in u):raise ValueError("invalid device")
        seen.add(i);out[i]=(p.hostname,p.port or 443,route,num(x["expected"],200,399))
    return out
def run(d):
    table=plan(d);out=[];seen=set()
    for x in rows(d["observations"],32):
        i=ident(x["id"]);s=num(x["status"],0,599);ms=num(x["elapsed_ms"],0,60000)
        if i not in table or i in seen:raise ValueError("unknown observation")
        seen.add(i);out.append({"id":i,"status":s,"elapsed_ms":ms,"state":"healthy" if s==table[i][3] else "unreachable" if s==0 else "unexpected_status"})
    return {"devices":out,"missing":sorted(set(table)-seen)}
def live(d):
    out=[]
    for i,(host,port,route,expected) in plan(d).items():
        t=time.monotonic();c=http.client.HTTPSConnection(host,port,timeout=5,context=ssl.create_default_context());status=0
        try:c.request("GET",route,headers={"Connection":"close"});status=c.getresponse().status
        except (OSError,http.client.HTTPException):pass
        finally:c.close()
        out.append({"id":i,"status":status,"elapsed_ms":min(60000,int((time.monotonic()-t)*1000))})
    return run(dict(d,observations=out))
