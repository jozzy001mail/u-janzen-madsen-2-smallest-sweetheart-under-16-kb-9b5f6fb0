import json,os,re
W=re.compile(r"[^\W_]+")
M={"happy":"yay","sad":"sorry","tired":"rest","anxious":"breathe","angry":"vent","excited":"woohoo","lonely":"company","bored":"game"}
def w(s):return W.findall(s)
def n(s):return [x for x in w(s) if x!="I" and x[0].isupper()]
f=os.listdir("/input")[0]
d=json.load(open("/input/"+f,"rb"))
m={x.lower() for x in w(d["message"]) if len(x)>=3}
u=[];r=[]
for h in d["history"]:
 if h.startswith("user: "):
  l=h[6:]
  if any(len(x)>=3 and x.lower() in m for x in w(l)):u.append(l)
for l in u:
 for x in n(l):
  if x not in r:r.append(x)
s=f"{d['name']}, {M[d['mood']]}! "
if r:s+="thinking of "+" and ".join(r)+", "
s+="i am right here with you, listening closely."
c=[h[11:] for h in d["history"] if h.startswith("companion: ")]
if c and [x.lower() for x in w(c[-1])]==[x.lower() for x in w(s)]:s+=" again"
os.makedirs("/output",exist_ok=True)
json.dump({"reply":s,"remember":n(d["message"])},open("/output/"+f[:-3]+".out","w",encoding="utf-8"),ensure_ascii=False)
