import json,os,re
W=lambda s:re.findall(r'[^\W_]+',s)
f=os.listdir('/input')[0]
c=json.load(open('/input/'+f))
n,m,h,g=c.values()
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}[m]
G={w.lower() for w in W(g) if len(w)>2}
U=[x[6:] for x in h if x[0]=='u']
N=[w for u in U if any(len(v)>2 and v.lower() in G for v in W(u)) for w in W(u) if w[0].isupper() and w!='I']
R=f"{n}, {M}! tell me more."+(" I remember "+" and ".join(N)+"." if N else "")
C=[x[11:] for x in h if x[0]=='c']
if C and [w.lower() for w in W(R)]==[w.lower() for w in W(C[-1])]:R+=' again.'
if len(R)>400:R=f"{n}, {M} "+" ".join(N)
A=list(dict.fromkeys(w for w in W(g) if w[0].isupper() and w!='I'))
E=[];s=''
for w in A:
 if len(s)+1+len(w)>100:E.append(s);s=w
 else:s=s+' '+w if s else w
if s:E.append(s)
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':R,'remember':E})+'\n')
