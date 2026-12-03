import json,os,re
I=os.getenv('MAKEFUN_INPUT_DIR')or'/input'
O=os.getenv('MAKEFUN_OUTPUT_DIR')or'/output'
F=re.compile(r'[^\W_]+')
W=lambda s:F.findall(s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
f=os.listdir(I)[0]
d=json.load(open(I+'/'+f,encoding='utf-8'))
n,m,h,g=d.values()
w={x.lower()for x in W(g)if len(x)>2}
R=[]
for t in h:
 if t[:6]=='user: 'and any(len(x)>2 and x.lower()in w for x in W(t[6:])):R+=N(t[6:])
R=list(dict.fromkeys(R))
E=N(g)
p='Oh %s, %s!'%(n,M[m])
if R:p+=' I remember '+', '.join(R)+'.'
L=[t[11:]for t in h[::-1]if t[:11]=='companion: ']
if L and[w.lower()for w in W(p)]==[w.lower()for w in W(L[0])]:p+=' Again.'
os.makedirs(O,exist_ok=True)
open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':E})+'\n')
