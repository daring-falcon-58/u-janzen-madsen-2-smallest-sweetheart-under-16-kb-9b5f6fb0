import json,os,re
M={'hy':'yay','sd':'hug','td':'nap','as':'safe','ay':'vent','ed':'hype','ly':'alone','bd':'game'}
W=lambda s:re.findall(r'\w+',s)
N=lambda w:w[0].isupper()
f=os.listdir('/input')[0]
c=json.load(open('/input/'+f))
m=c['message'];k=c['mood']
g={w.lower()for w in W(m)if len(w)>2}
R=[]
for h in c['history']:
 if h[:6]=='user: ':
  t=W(h[6:])
  if any(len(w)>2and w.lower()in g for w in t):R+=[w for w in t if N(w)]
T=[w for w in W(m)if N(w)]
o={'reply':c['name']+', '+M[k[0]+k[-1]]+' again'+(' '+' '.join(R)if R else''),'remember':[' '.join(T)]if T else[]}
open(f'/output/{f[:-3]}.out','w').write(json.dumps(o)+'\n')
