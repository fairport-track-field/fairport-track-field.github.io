import re,sys,unicodedata
EV={'55 Meter Dash':'55m','300 Meter Dash':'300m','600 Meter Run':'600m','1000 Meter Run':'1000m','1500 Meter Run':'1500m','1600 Meter Run':'1600m',
 '3200 Meter Run':'3200m','3000 Meter Run':'3000m','55 Meter Hurdles':'55mH','1500 Meter Race Walk':'RW','High Jump':'HJ','Pole Vault':'PV','Long Jump':'LJ','Triple Jump':'TJ','Shot Put':'SP','Weight Throw':'WT'}
FIELD={'HJ','PV','LJ','TJ','SP','WT'}
def val(m):
    m=m.strip().lstrip('J')
    if '-' in m: f,i=m.split('-'); return int(f)*12+float(i)
    if ':' in m: a,b=m.split(':'); return int(a)*60+float(b)
    return float(m)
NICK={'nathan':'nate','nate':'nate','tj':'tj','t.j.':'tj','benjamin':'ben','ben':'ben','joseph':'joey','joey':'joey','patrick':'patty','pat':'patty','patty':'patty',
 'remington':'remi','remi':'remi','charles':'charlie','charlie':'charlie','zachary':'zach','zach':'zach','gabriel':'gabe','gabe':'gabe','emmet':'emmett','emmett':'emmett',
 'caelan':'caelen','caelen':'caelen','souksanh':'souk','souk':'souk','theodore':'teddy','teddy':'teddy','evie':'genevieve','genevieve':'genevieve',
 'lilli':'lilly','lilly':'lilly','lillian':'lilly','lilliana':'lilly','thaliana':'thali','thali':'thali','abigail':'abby','abby':'abby','hilary':'hillary','hillary':'hillary',
 'aryanna':'ary','ary':'ary','gabriella':'gabby','gabby':'gabby','elizabeth':'libby','libby':'libby','eliana':'eliana','ellie':'eliana','shayla-marie':'shayla','katherine':'katie','katie':'katie','luci':'lucia','lucia':'lucia'}
def key(n):
    n=n.replace('â€™',"'").replace('’',"'").replace('Â­','')
    n=re.sub(r'\b(III|IV|Jr\.?)\b','',n)
    n=n.replace('T. J.','TJ')
    p=n.lower().split()
    if not p: return None
    f=NICK.get(p[0],p[0]); l=p[-1]
    return (f,l)
def load_prev(path):
    P={}
    for line in open(path):
        e,n,m=line.rstrip('\n').split('\t')
        P[(e,)+key(n)]=(m,val(m))
    return P
def today(path,gender):
    res=[];g=ev=None
    for line in open(path,encoding='utf-8',errors='replace'):
        m=re.match(r'^(Girls|Boys) (.+?)\s*$',line)
        if m: g=m[1].lower(); ev=EV.get(m[2].strip()); continue
        if g!=gender or not ev or 'Fairport' not in line: continue
        m=re.match(r'^\s*(\d+|--)\s+(.+?)\s{2,}(\d+)\s+Fairport\s+(\S+)',line)
        if not m: continue
        pl,name,yr,mark=m.groups(); name=re.sub(r'\*$','',name.strip())
        if mark in ('DNF','NH','FS','FOUL','DQ'): continue
        res.append((ev,name,mark))
    return res
