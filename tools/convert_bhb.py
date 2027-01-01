import json,math,sys,os
src,dst=sys.argv[1],sys.argv[2]
d=json.load(open(src))
lat0=d['center'][0]
kx=111320*math.cos(math.radians(lat0));ky=110540
xy=lambda p:(p[1]*kx,p[0]*ky)
r6=lambda p:[round(p[0],7),round(p[1],7)]
holes=[]
for h in d['holes']:
    start=h['bend'] or h['tee'];g=h['gc']
    sx,sy=xy(start);gx,gy=xy(g);L=math.hypot(gx-sx,gy-sy);ux,uy=(gx-sx)/L,(gy-sy)/L
    proj=lambda p:((xy(p)[0]-sx)*ux+(xy(p)[1]-sy)*uy)
    pts=sorted(h['green'],key=proj)
    # hazards along the whole tee->green line (and bend leg)
    legs=[(h['tee'],h['bend'] or g)]+([(h['bend'],g)] if h['bend'] else [])
    hz=[]
    def scan(name,poly,w=22,closed=True):
        best=None
        # add a point every ~4 m: a long straight edge or drain can cross the hole with no corner near it
        ring=poly+[poly[0]] if closed else poly
        poly=[[p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n] for p,q in zip(ring,ring[1:]) for n in [max(1,int(math.dist(xy(p),xy(q))//4))] for i in range(n)]+[ring[-1]]
        for a,b in legs:
            ax,ay=xy(a);bx,by=xy(b);LL=math.hypot(bx-ax,by-ay);vx,vy=(bx-ax)/LL,(by-ay)/LL
            near=[p for p in poly if 20<((xy(p)[0]-ax)*vx+(xy(p)[1]-ay)*vy)<LL-5 and abs(-(xy(p)[0]-ax)*vy+(xy(p)[1]-ay)*vx)<w]
            if near:
                near.sort(key=lambda p:math.hypot(xy(p)[0]-ax,xy(p)[1]-ay))
                best={'name':name,'f':r6(near[0]),'b':r6(near[-1])};break
        if best: hz.append(best)
    for b in d['bunkers']: scan('Bunker',b)
    for z in d['hazards']:
        if z['type'] in ('water','creek'): scan(z.get('name') or z['type'].title(),z['pts'],*((22,True) if z['shape']=='poly' else (8,False)))
    holes.append({'n':h['n'],'par':h['par'],'tee':r6(h['tee']),'green':{'f':r6(pts[0]),'c':r6(g),'b':r6(pts[-1])},'hazards':hz,'note':h.get('notes',''),'check':h['conf']=='low'})
json.dump({'name':d['name'],'short':d.get('short') or d['name'].replace(' Golf Club',''),'source':'bhb-gps public/courses/'+os.path.basename(src)+' v'+d['version'],'holes':holes},open(dst,'w'),indent=1)
for h in holes: print(h['n'],h['par'],[z['name'] for z in h['hazards']],'CHECK' if h['check'] else '')
