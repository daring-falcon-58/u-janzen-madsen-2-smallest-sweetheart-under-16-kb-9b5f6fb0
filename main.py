import json,os,re
M={'hy':'yay','sd':'hug','td':'nap','as':'safe','ay':'vent','ed':'hype','ly':'alone','bd':'game'}
f=os.listdir('/input')[0]
c=json.load(open('/input/'+f))
m=c['message']
g={w.lower()for w in re.findall(r'\w+',m)if len(w)>2}
R=[]
for h in c['history']:
 if h[:6]=='user: ':
  t=re.findall(r'\w+',h[6:])
  if any(w.lower()in g for w in t):R+=[w for w in t if w[0].isupper()]
T=[w for w in re.findall(r'\w+',m)if w[0].isupper()]
o={'reply':c['name']+', '+M[c['mood'][0]+c['mood'][-1]]+' again'+(' '+' '.join(R)if R else''),'remember':[' '.join(T)]if T else[]}
json.dump(o,open(f'/output/{f[:-3]}.out','w'))
