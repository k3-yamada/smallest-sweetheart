import json as j,re,os
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[w for w in W(s)if w[0].isupper()if w!='I']
I,O=[os.getenv('MAKEFUN_'+x+'_DIR','/'+x.lower())for x in('INPUT','OUTPUT')]
f=os.listdir(I)[0]
n,d,h,m=j.load(open(I+'/'+f)).values();S={w.lower()for w in W(m)if w[2:]}
p='happy yay sad hug tired nap anxious calm angry vent excited hype lonely alone bored game'.split()
j.dump(dict(reply=' '.join((n,p[p.index(d)+1],*sum((N(u)for x in h if'user:'==x[:5]for u in[x[6:]]if S&{w.lower()for w in W(u)if w[2:]}),[]),'a')),remember=N(m)),open(O+'/'+f[:-3]+'.out','w'))