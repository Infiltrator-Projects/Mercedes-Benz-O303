from pathlib import Path
import json
P=json.loads(Path(__file__).with_name('pack.json').read_text())
K=P['pack'];ID=P['id'];V=P['vehicles'];MAT='Lack_'+ID
coach=K in ('O302','O303')
classic=K=='O302'
AX=(2.94,-2.66)
DOORS=[(.20,1.07),(6.53,7.38)]
GLASS=[(1.12,2.43),(2.47,3.77),(3.81,5.13),(5.17,6.49),(7.42,8.51),(8.55,9.65),(9.69,10.79)]
LEFT=[(.18,1.33),(1.37,2.67),(2.71,4.02),(4.06,5.36),(5.40,6.70),(6.74,8.04),(8.08,9.38),(9.42,10.78)]
# UV rectangles in units of 4 master pixels
AT={'street':(12,10,1000,250),'door':(12,272,1000,250),
    'front':(10,535,250,275),'rear':(272,535,250,275),
    'wheel':(532,535,174,174),'tread':(716,535,48,174),'head':(774,535,98,98),
    'roof':(12,823,1000,190),'sign':(535,722,298,52),'plate':(780,647,136,34)}
for i,m in enumerate(['tire','iron','chrome','ivory','ruby','rubber','red','amber','mirror','white','black','steel']):
    AT[m]=(537+i*39,785,28,24)
# Successive gradient stops derive from the chosen enamel colour.
colours=['b12528','96541c','256779','365886','23735d','863639','e0a631','efead4','45484a','649b9c','31553b','944525','52779a','6c6743','c6512d','7e7c72','423449','76272f','158a8a','a0b2b7','bf8a42','1c3551']
if K=='O303':colours[:5]=['85462c','19615a','2a4566','863b4b','497699']
def tone(c,t):
    return ''.join('%02x'%min(255,max(0,round(int(c[i:i+2],16)*t))) for i in (0,2,4))
def palette(c):return ' '.join(tone(c,t) for t in [.64,1.08,1.21,1.02,.86,.56])
