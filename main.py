import json,os,unicodedata as u
M=dict(zip("happy sad tired anxious angry excited lonely bored".split(),"yay sorry rest breathe vent woohoo beside game".split()))
def W(s):return"".join(c if u.category(c)[0]in"LN"else" "for c in s).split()
def N(s):return[w for w in W(s)if w!="I"and u.category(w[0])=="Lu"]
def A(c):
 g=c["message"];s={w.lower()for w in W(g)if len(w)>2};R=[]
 for h in c["history"]:
  if h[:6]=="user: ":
   l=h[6:]
   if any(len(w)>2and w.lower()in s for w in W(l)):
    for n in N(l):
     if n not in R:R.append(n)
 r="Oh %s, %s."%(c["name"],M[c["mood"]])
 if R:r+=" I remember "+" and ".join(R)+"."
 C=[h[11:]for h in c["history"]if h[:11]=="companion: "]
 if C and[w.lower()for w in W(C[-1])]==[w.lower()for w in W(r)]:r+=" truly."
 return{"reply":r,"remember":["mentioned "+n for n in dict.fromkeys(N(g))]}
os.makedirs("/output",exist_ok=True)
for f in os.listdir("/input"):
 open("/output/"+f[:-3]+".out","w").write(json.dumps(A(json.load(open("/input/"+f))))+"\n")
